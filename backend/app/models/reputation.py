from datetime import datetime
from app import db


class ReputationScore(db.Model):
    """Model for storing reputation scores from various platforms."""
    __tablename__ = 'reputation_scores'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)

    # Reputation platforms
    platform = db.Column(db.String(50), nullable=False)  # 'ethos', 'repufi', etc.

    # Score data
    overall_score = db.Column(db.Float)
    credibility_score = db.Column(db.Float)
    activity_score = db.Column(db.Float)
    influence_score = db.Column(db.Float)

    # Raw data from platform
    raw_data = db.Column(db.JSON)

    # Timestamps
    fetched_at = db.Column(db.DateTime, default=datetime.utcnow)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    user = db.relationship('User', back_populates='reputation_scores')

    def to_dict(self):
        """Convert reputation score to dictionary."""
        return {
            'id': self.id,
            'platform': self.platform,
            'overall_score': self.overall_score,
            'credibility_score': self.credibility_score,
            'activity_score': self.activity_score,
            'influence_score': self.influence_score,
            'fetched_at': self.fetched_at.isoformat() if self.fetched_at else None
        }

    def __repr__(self):
        return f'<ReputationScore {self.platform} for user_id={self.user_id}>'
