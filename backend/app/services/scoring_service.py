from typing import Dict, List, Any
from datetime import datetime
from app import db
from app.models import User, UserTrait, ReputationScore
from .analysis_service import AnalysisService


class ScoringService:
    """Service for calculating overall reputation scores and traits."""

    def __init__(self):
        self.analysis_service = AnalysisService()

    def calculate_overall_reputation(self, user: User) -> float:
        """
        Calculate overall reputation score based on multiple factors.

        Args:
            user: User model instance

        Returns:
            Overall reputation score (0-100)
        """
        score = 50.0  # Start neutral

        # Get user traits
        traits = {t.trait_name: t.trait_value for t in user.traits}

        # Get external reputation scores
        ethos_score = self._get_latest_score(user, 'ethos')

        # Weight different factors
        weights = {
            'ethos_score': 0.3,
            'seriousness': 0.2,
            'shill_penalty': 0.2,
            'engagement': 0.15,
            'authenticity': 0.15
        }

        # Ethos score (if available)
        if ethos_score:
            score += (ethos_score.overall_score - 50) * weights['ethos_score']

        # Seriousness boosts credibility
        seriousness = traits.get('seriousness_score', 50)
        score += (seriousness - 50) * weights['seriousness']

        # Shilling reduces score
        shill_score = traits.get('shill_score', 0)
        score -= shill_score * weights['shill_penalty']

        # Engagement metrics
        if user.followers_count > 0:
            engagement_ratio = min(user.following_count / user.followers_count, 2)
            # Penalize if following way more than followers
            if engagement_ratio > 1.5:
                score -= 10
            elif engagement_ratio < 0.5:
                score += 5  # Small boost for popular accounts

        # Authenticity (verified accounts, age)
        if user.verified:
            score += 10

        # Account age (if we can determine it)
        if user.created_at:
            days_old = (datetime.utcnow() - user.created_at).days
            if days_old > 365:  # Account older than 1 year
                score += 5

        return max(0.0, min(100.0, score))

    def update_user_traits(self, user: User, aggregated_scores: Dict[str, Any]) -> None:
        """
        Update or create user traits in the database.

        Args:
            user: User model instance
            aggregated_scores: Dictionary of trait scores
        """
        labels = self.analysis_service.get_trait_labels(aggregated_scores)

        trait_mappings = {
            'reply_guy_score': 'reply_guy',
            'shill_score': 'shill',
            'seriousness_score': 'seriousness',
            'spam_score': 'spam',
            'retweet_ratio': 'retweet',
            'original_content_ratio': 'originality'
        }

        for score_key, trait_name in trait_mappings.items():
            if score_key in aggregated_scores:
                value = aggregated_scores[score_key]
                label = labels.get(trait_name.replace('_score', ''), '')

                # Check if trait already exists
                existing_trait = UserTrait.query.filter_by(
                    user_id=user.id,
                    trait_name=trait_name
                ).first()

                if existing_trait:
                    existing_trait.trait_value = value
                    existing_trait.trait_label = label
                    existing_trait.analyzed_at = datetime.utcnow()
                else:
                    new_trait = UserTrait(
                        user_id=user.id,
                        trait_name=trait_name,
                        trait_value=value,
                        trait_label=label,
                        confidence=0.8  # Default confidence
                    )
                    db.session.add(new_trait)

        db.session.commit()

    def create_repufi_score(self, user: User) -> None:
        """
        Create RepuFi overall reputation score.

        Args:
            user: User model instance
        """
        overall = self.calculate_overall_reputation(user)

        # Get individual components
        traits = {t.trait_name: t.trait_value for t in user.traits}

        # Calculate component scores
        credibility = 100 - traits.get('shill_score', 0)
        activity = min(100, (user.tweet_count / 1000) * 100) if user.tweet_count else 0
        influence = min(100, (user.followers_count / 10000) * 100) if user.followers_count else 0

        # Check if RepuFi score already exists
        existing_score = ReputationScore.query.filter_by(
            user_id=user.id,
            platform='repufi'
        ).first()

        if existing_score:
            existing_score.overall_score = overall
            existing_score.credibility_score = credibility
            existing_score.activity_score = activity
            existing_score.influence_score = influence
            existing_score.fetched_at = datetime.utcnow()
            existing_score.raw_data = {
                'traits': {t.trait_name: t.trait_value for t in user.traits}
            }
        else:
            new_score = ReputationScore(
                user_id=user.id,
                platform='repufi',
                overall_score=overall,
                credibility_score=credibility,
                activity_score=activity,
                influence_score=influence,
                raw_data={
                    'traits': {t.trait_name: t.trait_value for t in user.traits}
                }
            )
            db.session.add(new_score)

        db.session.commit()

    def _get_latest_score(self, user: User, platform: str) -> ReputationScore:
        """Get the latest reputation score for a platform."""
        return ReputationScore.query.filter_by(
            user_id=user.id,
            platform=platform
        ).order_by(ReputationScore.fetched_at.desc()).first()
