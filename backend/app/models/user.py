from datetime import datetime
from app import db


class User(db.Model):
    """User model for storing Twitter user information."""
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    twitter_id = db.Column(db.String(50), unique=True, nullable=False, index=True)
    username = db.Column(db.String(50), nullable=False)
    display_name = db.Column(db.String(100))
    profile_image_url = db.Column(db.String(500))
    bio = db.Column(db.Text)
    followers_count = db.Column(db.Integer, default=0)
    following_count = db.Column(db.Integer, default=0)
    tweet_count = db.Column(db.Integer, default=0)
    verified = db.Column(db.Boolean, default=False)

    # OAuth tokens
    access_token = db.Column(db.String(500))
    refresh_token = db.Column(db.String(500))
    token_expires_at = db.Column(db.DateTime)

    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_analyzed_at = db.Column(db.DateTime)

    # Relationships
    reputation_scores = db.relationship('ReputationScore', back_populates='user', cascade='all, delete-orphan')
    traits = db.relationship('UserTrait', back_populates='user', cascade='all, delete-orphan')
    tweet_analyses = db.relationship('TweetAnalysis', back_populates='user', cascade='all, delete-orphan')

    def to_dict(self):
        """Convert user to dictionary."""
        return {
            'id': self.id,
            'twitter_id': self.twitter_id,
            'username': self.username,
            'display_name': self.display_name,
            'profile_image_url': self.profile_image_url,
            'bio': self.bio,
            'followers_count': self.followers_count,
            'following_count': self.following_count,
            'tweet_count': self.tweet_count,
            'verified': self.verified,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'last_analyzed_at': self.last_analyzed_at.isoformat() if self.last_analyzed_at else None
        }

    def __repr__(self):
        return f'<User {self.username}>'
