import os
from datetime import timedelta


class Config:
    """Base configuration."""
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY', 'jwt-secret-key-change-in-production')
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=24)

    # Twitter API
    TWITTER_CLIENT_ID = os.environ.get('TWITTER_CLIENT_ID', '')
    TWITTER_CLIENT_SECRET = os.environ.get('TWITTER_CLIENT_SECRET', '')
    TWITTER_REDIRECT_URI = os.environ.get('TWITTER_REDIRECT_URI', 'http://localhost:3000/auth/callback')

    # Ethos API
    ETHOS_API_KEY = os.environ.get('ETHOS_API_KEY', '')
    ETHOS_API_URL = os.environ.get('ETHOS_API_URL', 'https://api.ethos.network/v1')

    # Application settings
    USE_MOCK_DATA = os.environ.get('USE_MOCK_DATA', 'true').lower() == 'true'
    TWEETS_TO_ANALYZE = int(os.environ.get('TWEETS_TO_ANALYZE', '100'))


class DevelopmentConfig(Config):
    """Development configuration."""
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL',
        'sqlite:///repufi_dev.db'
    )


class ProductionConfig(Config):
    """Production configuration."""
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL')

    # Ensure required env vars are set in production
    if not SQLALCHEMY_DATABASE_URI:
        raise ValueError("DATABASE_URL must be set in production")


class TestingConfig(Config):
    """Testing configuration."""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///test.db'
    USE_MOCK_DATA = True


config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
