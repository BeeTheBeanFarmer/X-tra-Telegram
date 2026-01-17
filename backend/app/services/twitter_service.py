import os
import requests
from typing import Dict, List, Optional, Any
from datetime import datetime, timedelta
from flask import current_app
import random


class TwitterService:
    """Service for interacting with Twitter API."""

    def __init__(self):
        self.client_id = current_app.config.get('TWITTER_CLIENT_ID')
        self.client_secret = current_app.config.get('TWITTER_CLIENT_SECRET')
        self.redirect_uri = current_app.config.get('TWITTER_REDIRECT_URI')
        self.use_mock = current_app.config.get('USE_MOCK_DATA', True)

        # Twitter API v2 endpoints
        self.base_url = 'https://api.twitter.com/2'
        self.auth_url = 'https://twitter.com/i/oauth2/authorize'
        self.token_url = 'https://api.twitter.com/2/oauth2/token'

    def get_authorization_url(self, state: str) -> str:
        """
        Generate Twitter OAuth 2.0 authorization URL.

        Args:
            state: Random state for CSRF protection

        Returns:
            Authorization URL
        """
        if self.use_mock:
            return f"http://localhost:3000/auth/callback?code=mock_code&state={state}"

        scopes = ['tweet.read', 'users.read', 'follows.read']
        params = {
            'response_type': 'code',
            'client_id': self.client_id,
            'redirect_uri': self.redirect_uri,
            'scope': ' '.join(scopes),
            'state': state,
            'code_challenge': 'challenge',
            'code_challenge_method': 'plain'
        }

        query_string = '&'.join([f'{k}={v}' for k, v in params.items()])
        return f"{self.auth_url}?{query_string}"

    def exchange_code_for_token(self, code: str) -> Dict[str, Any]:
        """
        Exchange authorization code for access token.

        Args:
            code: Authorization code from callback

        Returns:
            Dictionary with token information
        """
        if self.use_mock:
            return {
                'access_token': 'mock_access_token',
                'refresh_token': 'mock_refresh_token',
                'expires_in': 7200,
                'token_type': 'bearer'
            }

        data = {
            'code': code,
            'grant_type': 'authorization_code',
            'client_id': self.client_id,
            'redirect_uri': self.redirect_uri,
            'code_verifier': 'challenge'
        }

        response = requests.post(
            self.token_url,
            auth=(self.client_id, self.client_secret),
            data=data
        )

        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"Token exchange failed: {response.text}")

    def get_user_profile(self, access_token: str) -> Dict[str, Any]:
        """
        Fetch user profile from Twitter.

        Args:
            access_token: Twitter access token

        Returns:
            User profile data
        """
        if self.use_mock:
            return self._get_mock_user_profile()

        headers = {'Authorization': f'Bearer {access_token}'}
        params = {
            'user.fields': 'description,public_metrics,verified,created_at,profile_image_url'
        }

        response = requests.get(
            f'{self.base_url}/users/me',
            headers=headers,
            params=params
        )

        if response.status_code == 200:
            data = response.json()['data']
            return self._format_user_data(data)
        else:
            raise Exception(f"Failed to fetch user profile: {response.text}")

    def get_user_tweets(self, user_id: str, access_token: str, max_results: int = 100) -> List[Dict[str, Any]]:
        """
        Fetch user's recent tweets.

        Args:
            user_id: Twitter user ID
            access_token: Twitter access token
            max_results: Maximum number of tweets to fetch (default 100)

        Returns:
            List of tweet data
        """
        if self.use_mock:
            return self._get_mock_tweets(max_results)

        headers = {'Authorization': f'Bearer {access_token}'}
        params = {
            'max_results': min(max_results, 100),
            'tweet.fields': 'created_at,public_metrics,referenced_tweets,entities',
            'exclude': 'replies,retweets'  # Can be adjusted based on needs
        }

        response = requests.get(
            f'{self.base_url}/users/{user_id}/tweets',
            headers=headers,
            params=params
        )

        if response.status_code == 200:
            data = response.json()
            tweets = data.get('data', [])
            return [self._format_tweet_data(tweet) for tweet in tweets]
        else:
            raise Exception(f"Failed to fetch tweets: {response.text}")

    def _format_user_data(self, data: Dict) -> Dict[str, Any]:
        """Format Twitter API user data to our schema."""
        metrics = data.get('public_metrics', {})
        return {
            'twitter_id': data['id'],
            'username': data['username'],
            'display_name': data['name'],
            'bio': data.get('description', ''),
            'profile_image_url': data.get('profile_image_url', ''),
            'followers_count': metrics.get('followers_count', 0),
            'following_count': metrics.get('following_count', 0),
            'tweet_count': metrics.get('tweet_count', 0),
            'verified': data.get('verified', False)
        }

    def _format_tweet_data(self, tweet: Dict) -> Dict[str, Any]:
        """Format Twitter API tweet data to our schema."""
        metrics = tweet.get('public_metrics', {})
        entities = tweet.get('entities', {})

        # Determine if it's a reply or retweet
        referenced = tweet.get('referenced_tweets', [])
        is_reply = any(ref['type'] == 'replied_to' for ref in referenced)
        is_retweet = any(ref['type'] == 'retweeted' for ref in referenced)

        return {
            'tweet_id': tweet['id'],
            'text': tweet['text'],
            'created_at': tweet.get('created_at'),
            'retweet_count': metrics.get('retweet_count', 0),
            'reply_count': metrics.get('reply_count', 0),
            'like_count': metrics.get('like_count', 0),
            'quote_count': metrics.get('quote_count', 0),
            'is_reply': is_reply,
            'is_retweet': is_retweet,
            'mentions_count': len(entities.get('mentions', [])),
            'hashtags_count': len(entities.get('hashtags', [])),
            'urls_count': len(entities.get('urls', []))
        }

    def _get_mock_user_profile(self) -> Dict[str, Any]:
        """Generate mock user profile for testing."""
        return {
            'twitter_id': 'mock_12345',
            'username': 'crypto_analyst',
            'display_name': 'Crypto Analyst',
            'bio': 'Blockchain researcher and crypto enthusiast. Not financial advice.',
            'profile_image_url': 'https://via.placeholder.com/150',
            'followers_count': 5420,
            'following_count': 892,
            'tweet_count': 3245,
            'verified': False
        }

    def _get_mock_tweets(self, count: int) -> List[Dict[str, Any]]:
        """Generate mock tweets for testing."""
        tweets = []
        shill_templates = [
            "🚀 Don't miss out on ${token}! Presale starting soon! #crypto #moonshot",
            "Just aped into ${token}! This is going to 100x! 💎🙌",
            "#{token} whitelist is open! Get in before it's too late! 🔥",
        ]

        serious_templates = [
            "Analysis of recent market trends suggests increased institutional interest in Layer 2 solutions.",
            "Interesting data showing correlation between on-chain metrics and price action.",
            "Research thread on the evolution of DeFi protocols and their impact on traditional finance.",
        ]

        reply_templates = [
            "@user Great point! I've been thinking about this too.",
            "@influencer Totally agree with your analysis here.",
            "@dev When is the next update scheduled?",
        ]

        templates = shill_templates + serious_templates + reply_templates

        for i in range(count):
            template = random.choice(templates)
            is_reply = template.startswith('@')
            is_shill = any(word in template for word in ['🚀', 'aped', 'whitelist', '100x'])

            tweets.append({
                'tweet_id': f'mock_tweet_{i}',
                'text': template.replace('${token}', f'TOKEN{random.randint(1,999)}'),
                'created_at': (datetime.utcnow() - timedelta(days=random.randint(0, 30))).isoformat(),
                'retweet_count': random.randint(0, 50),
                'reply_count': random.randint(0, 20),
                'like_count': random.randint(0, 100),
                'quote_count': random.randint(0, 10),
                'is_reply': is_reply,
                'is_retweet': False,
                'mentions_count': len([w for w in template.split() if w.startswith('@')]),
                'hashtags_count': len([w for w in template.split() if w.startswith('#')]),
                'urls_count': 0
            })

        return tweets
