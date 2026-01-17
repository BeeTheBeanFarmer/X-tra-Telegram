from datetime import datetime
from app import db


class UserTrait(db.Model):
    """Model for storing analyzed user traits."""
    __tablename__ = 'user_traits'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)

    # Trait types
    trait_name = db.Column(db.String(50), nullable=False)  # 'shill_score', 'reply_guy_score', 'seriousness_score', etc.
    trait_value = db.Column(db.Float, nullable=False)  # Score from 0-100
    trait_label = db.Column(db.String(50))  # 'High', 'Medium', 'Low', 'Moderate Shiller', etc.

    # Supporting data
    evidence = db.Column(db.JSON)  # Examples, counts, patterns
    confidence = db.Column(db.Float)  # Confidence level 0-1

    # Timestamps
    analyzed_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    user = db.relationship('User', back_populates='traits')

    def to_dict(self):
        """Convert trait to dictionary."""
        return {
            'id': self.id,
            'trait_name': self.trait_name,
            'trait_value': self.trait_value,
            'trait_label': self.trait_label,
            'evidence': self.evidence,
            'confidence': self.confidence,
            'analyzed_at': self.analyzed_at.isoformat() if self.analyzed_at else None
        }

    def __repr__(self):
        return f'<UserTrait {self.trait_name}={self.trait_value} for user_id={self.user_id}>'


class TweetAnalysis(db.Model):
    """Model for storing individual tweet analysis."""
    __tablename__ = 'tweet_analyses'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    tweet_id = db.Column(db.String(50), unique=True, nullable=False, index=True)

    # Tweet content
    text = db.Column(db.Text)
    created_at_twitter = db.Column(db.DateTime)

    # Engagement metrics
    retweet_count = db.Column(db.Integer, default=0)
    reply_count = db.Column(db.Integer, default=0)
    like_count = db.Column(db.Integer, default=0)
    quote_count = db.Column(db.Integer, default=0)

    # Analysis results
    is_reply = db.Column(db.Boolean, default=False)
    is_retweet = db.Column(db.Boolean, default=False)
    is_quote = db.Column(db.Boolean, default=False)
    mentions_count = db.Column(db.Integer, default=0)
    hashtags_count = db.Column(db.Integer, default=0)
    urls_count = db.Column(db.Integer, default=0)

    # Trait indicators
    shill_indicators = db.Column(db.JSON)  # Keywords, patterns suggesting shilling
    seriousness_score = db.Column(db.Float)  # 0-1 score for this tweet
    sentiment_score = db.Column(db.Float)  # -1 to 1
    spam_likelihood = db.Column(db.Float)  # 0-1

    # Timestamps
    analyzed_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    user = db.relationship('User', back_populates='tweet_analyses')

    def to_dict(self):
        """Convert tweet analysis to dictionary."""
        return {
            'id': self.id,
            'tweet_id': self.tweet_id,
            'text': self.text,
            'created_at': self.created_at_twitter.isoformat() if self.created_at_twitter else None,
            'retweet_count': self.retweet_count,
            'reply_count': self.reply_count,
            'like_count': self.like_count,
            'is_reply': self.is_reply,
            'is_retweet': self.is_retweet,
            'shill_indicators': self.shill_indicators,
            'seriousness_score': self.seriousness_score,
            'sentiment_score': self.sentiment_score
        }

    def __repr__(self):
        return f'<TweetAnalysis tweet_id={self.tweet_id}>'
