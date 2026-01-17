import requests
from typing import Dict, Optional, Any
from flask import current_app
import random


class EthosService:
    """Service for interacting with Ethos reputation API."""

    def __init__(self):
        self.api_key = current_app.config.get('ETHOS_API_KEY')
        self.api_url = current_app.config.get('ETHOS_API_URL')
        self.use_mock = current_app.config.get('USE_MOCK_DATA', True)

    def get_reputation_score(self, twitter_username: str) -> Optional[Dict[str, Any]]:
        """
        Fetch reputation score from Ethos for a Twitter user.

        Args:
            twitter_username: Twitter username (without @)

        Returns:
            Dictionary with reputation data or None if not found
        """
        if self.use_mock:
            return self._get_mock_ethos_score(twitter_username)

        if not self.api_key:
            raise ValueError("Ethos API key not configured")

        headers = {
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'application/json'
        }

        try:
            response = requests.get(
                f'{self.api_url}/reputation/twitter/{twitter_username}',
                headers=headers,
                timeout=10
            )

            if response.status_code == 200:
                return self._format_ethos_data(response.json())
            elif response.status_code == 404:
                return None
            else:
                raise Exception(f"Ethos API error: {response.status_code} - {response.text}")

        except requests.exceptions.RequestException as e:
            raise Exception(f"Failed to connect to Ethos API: {str(e)}")

    def get_reputation_by_address(self, eth_address: str) -> Optional[Dict[str, Any]]:
        """
        Fetch reputation score from Ethos for an Ethereum address.

        Args:
            eth_address: Ethereum wallet address

        Returns:
            Dictionary with reputation data or None if not found
        """
        if self.use_mock:
            return self._get_mock_ethos_score(eth_address)

        if not self.api_key:
            raise ValueError("Ethos API key not configured")

        headers = {
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'application/json'
        }

        try:
            response = requests.get(
                f'{self.api_url}/reputation/address/{eth_address}',
                headers=headers,
                timeout=10
            )

            if response.status_code == 200:
                return self._format_ethos_data(response.json())
            elif response.status_code == 404:
                return None
            else:
                raise Exception(f"Ethos API error: {response.status_code} - {response.text}")

        except requests.exceptions.RequestException as e:
            raise Exception(f"Failed to connect to Ethos API: {str(e)}")

    def _format_ethos_data(self, data: Dict) -> Dict[str, Any]:
        """
        Format Ethos API response to our standard schema.

        Note: This is a best-guess schema. Actual Ethos API response may differ.
        Adjust based on actual Ethos API documentation.
        """
        return {
            'overall_score': data.get('score', 0),
            'credibility_score': data.get('credibility', 0),
            'activity_score': data.get('activity', 0),
            'influence_score': data.get('influence', 0),
            'raw_data': data
        }

    def _get_mock_ethos_score(self, identifier: str) -> Dict[str, Any]:
        """
        Generate mock Ethos reputation score for testing.

        Args:
            identifier: Twitter username or ETH address

        Returns:
            Mock reputation data
        """
        # Use identifier hash to generate consistent scores for same user
        seed = sum(ord(c) for c in identifier)
        random.seed(seed)

        # Generate scores between 0-100
        overall = random.randint(40, 90)
        credibility = random.randint(30, 95)
        activity = random.randint(20, 100)
        influence = random.randint(10, 85)

        return {
            'overall_score': overall,
            'credibility_score': credibility,
            'activity_score': activity,
            'influence_score': influence,
            'raw_data': {
                'identifier': identifier,
                'platform': 'twitter',
                'reviews_count': random.randint(5, 50),
                'positive_reviews': random.randint(0, 40),
                'negative_reviews': random.randint(0, 10),
                'vouches': random.randint(0, 20),
                'trust_score': round(random.uniform(0.3, 0.9), 2),
                'network_score': round(random.uniform(0.2, 0.8), 2),
                'mock': True
            }
        }
