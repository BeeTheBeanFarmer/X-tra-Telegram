import re
from typing import Dict, List, Any
from datetime import datetime
from textblob import TextBlob


class AnalysisService:
    """Service for analyzing tweets and detecting patterns."""

    # Keywords that suggest shilling behavior
    SHILL_KEYWORDS = [
        'airdrop', 'presale', 'whitelist', 'mint now', 'buy now', 'to the moon',
        'guaranteed', 'passive income', '100x', '1000x', 'gem', 'moonshot',
        'next bitcoin', 'lambo', 'wen moon', 'nfa', 'dyor', 'ape in',
        'floor price', 'bullish', 'bearish', 'wagmi', 'ngmi', 'gm ser'
    ]

    # Patterns for promotional content
    PROMO_PATTERNS = [
        r'\$[A-Z]{3,10}',  # Ticker symbols
        r'https?://\S+',  # URLs
        r'@\w+\s+@\w+\s+@\w+',  # Multiple mentions (tag spam)
        r'[🚀🔥💎💰🌙]{3,}',  # Excessive emojis
    ]

    def __init__(self):
        self.shill_keywords_lower = [k.lower() for k in self.SHILL_KEYWORDS]

    def analyze_tweet(self, tweet_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze a single tweet for various traits.

        Args:
            tweet_data: Dictionary containing tweet information

        Returns:
            Dictionary with analysis results
        """
        text = tweet_data.get('text', '')
        is_reply = tweet_data.get('is_reply', False)
        is_retweet = tweet_data.get('is_retweet', False)

        # Skip retweets for most analysis
        if is_retweet:
            return {
                'shill_indicators': [],
                'seriousness_score': 0.0,
                'sentiment_score': 0.0,
                'spam_likelihood': 0.0
            }

        return {
            'shill_indicators': self._detect_shill_patterns(text),
            'seriousness_score': self._calculate_seriousness(text),
            'sentiment_score': self._analyze_sentiment(text),
            'spam_likelihood': self._calculate_spam_likelihood(text, tweet_data)
        }

    def _detect_shill_patterns(self, text: str) -> List[str]:
        """Detect patterns and keywords that suggest shilling."""
        indicators = []
        text_lower = text.lower()

        # Check for shill keywords
        for keyword in self.shill_keywords_lower:
            if keyword in text_lower:
                indicators.append(f'keyword:{keyword}')

        # Check for promotional patterns
        for pattern in self.PROMO_PATTERNS:
            matches = re.findall(pattern, text)
            if matches:
                indicators.append(f'pattern:{pattern}')

        return indicators

    def _calculate_seriousness(self, text: str) -> float:
        """
        Calculate how serious/professional a tweet is (0-1 scale).
        Higher score = more serious.
        """
        score = 0.5  # Start neutral

        # Factors that increase seriousness
        if len(text) > 100:
            score += 0.1  # Longer, more thoughtful tweets

        # Check for proper capitalization and punctuation
        if text and text[0].isupper():
            score += 0.05

        if any(text.endswith(p) for p in ['.', '!', '?']):
            score += 0.05

        # Check for professional language indicators
        professional_indicators = ['analysis', 'research', 'data', 'study', 'report', 'insight']
        for indicator in professional_indicators:
            if indicator.lower() in text.lower():
                score += 0.05

        # Factors that decrease seriousness
        emoji_count = len(re.findall(r'[😀-🙏🚀-🛸💎-💰]', text))
        if emoji_count > 3:
            score -= 0.1 * (emoji_count / 10)

        # Excessive caps
        caps_ratio = sum(1 for c in text if c.isupper()) / max(len(text), 1)
        if caps_ratio > 0.3:
            score -= 0.2

        # Meme language
        meme_words = ['lol', 'lmao', 'rofl', 'bruh', 'based', 'cringe']
        meme_count = sum(1 for word in meme_words if word in text.lower())
        score -= 0.05 * meme_count

        return max(0.0, min(1.0, score))

    def _analyze_sentiment(self, text: str) -> float:
        """Analyze sentiment of the tweet (-1 to 1)."""
        try:
            blob = TextBlob(text)
            return blob.sentiment.polarity
        except:
            return 0.0

    def _calculate_spam_likelihood(self, text: str, tweet_data: Dict) -> float:
        """Calculate likelihood that tweet is spam (0-1)."""
        score = 0.0

        # High mention count
        mentions_count = tweet_data.get('mentions_count', 0)
        if mentions_count > 3:
            score += 0.3

        # High hashtag count
        hashtags_count = tweet_data.get('hashtags_count', 0)
        if hashtags_count > 5:
            score += 0.3

        # Multiple URLs
        urls_count = tweet_data.get('urls_count', 0)
        if urls_count > 2:
            score += 0.2

        # Excessive emojis
        emoji_count = len(re.findall(r'[😀-🙏🚀-🛸💎-💰]', text))
        if emoji_count > 5:
            score += 0.2

        return min(1.0, score)

    def aggregate_user_analysis(self, tweet_analyses: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Aggregate analysis from multiple tweets to determine overall user traits.

        Args:
            tweet_analyses: List of analyzed tweet data

        Returns:
            Dictionary with aggregated user traits
        """
        if not tweet_analyses:
            return {}

        total_tweets = len(tweet_analyses)
        reply_count = sum(1 for t in tweet_analyses if t.get('is_reply', False))
        retweet_count = sum(1 for t in tweet_analyses if t.get('is_retweet', False))

        # Count tweets with shill indicators
        shill_tweets = sum(1 for t in tweet_analyses
                          if t.get('shill_indicators') and len(t['shill_indicators']) > 0)

        # Average metrics
        avg_seriousness = sum(t.get('seriousness_score', 0) for t in tweet_analyses) / total_tweets
        avg_sentiment = sum(t.get('sentiment_score', 0) for t in tweet_analyses) / total_tweets
        avg_spam = sum(t.get('spam_likelihood', 0) for t in tweet_analyses) / total_tweets

        return {
            'reply_guy_score': (reply_count / total_tweets) * 100,  # 0-100
            'shill_score': (shill_tweets / total_tweets) * 100,  # 0-100
            'seriousness_score': avg_seriousness * 100,  # 0-100
            'retweet_ratio': (retweet_count / total_tweets) * 100,  # 0-100
            'sentiment_score': avg_sentiment,  # -1 to 1
            'spam_score': avg_spam * 100,  # 0-100
            'original_content_ratio': ((total_tweets - retweet_count) / total_tweets) * 100
        }

    def get_trait_labels(self, scores: Dict[str, float]) -> Dict[str, str]:
        """Convert numerical scores to human-readable labels."""
        labels = {}

        # Reply Guy Score
        reply_score = scores.get('reply_guy_score', 0)
        if reply_score > 70:
            labels['reply_guy'] = 'Heavy Reply Guy'
        elif reply_score > 40:
            labels['reply_guy'] = 'Moderate Reply Guy'
        elif reply_score > 15:
            labels['reply_guy'] = 'Occasional Replier'
        else:
            labels['reply_guy'] = 'Original Poster'

        # Shill Score
        shill_score = scores.get('shill_score', 0)
        if shill_score > 50:
            labels['shill'] = 'Heavy Shiller'
        elif shill_score > 25:
            labels['shill'] = 'Moderate Shiller'
        elif shill_score > 10:
            labels['shill'] = 'Occasional Promoter'
        else:
            labels['shill'] = 'Non-promotional'

        # Seriousness Score
        serious_score = scores.get('seriousness_score', 0)
        if serious_score > 70:
            labels['seriousness'] = 'Very Professional'
        elif serious_score > 50:
            labels['seriousness'] = 'Moderately Serious'
        elif serious_score > 30:
            labels['seriousness'] = 'Casual'
        else:
            labels['seriousness'] = 'Very Casual/Meme'

        # Sentiment
        sentiment = scores.get('sentiment_score', 0)
        if sentiment > 0.3:
            labels['sentiment'] = 'Positive'
        elif sentiment < -0.3:
            labels['sentiment'] = 'Negative'
        else:
            labels['sentiment'] = 'Neutral'

        return labels
