from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from datetime import datetime, timedelta
import secrets
from app import db
from app.models import User
from app.services import TwitterService

bp = Blueprint('auth', __name__, url_prefix='/api/auth')

# Store state tokens temporarily (in production, use Redis or similar)
auth_states = {}


@bp.route('/twitter/authorize', methods=['GET'])
def twitter_authorize():
    """Initiate Twitter OAuth flow."""
    try:
        twitter_service = TwitterService()

        # Generate random state for CSRF protection
        state = secrets.token_urlsafe(32)
        auth_states[state] = {'created_at': datetime.utcnow()}

        # Clean old states (older than 10 minutes)
        cutoff = datetime.utcnow() - timedelta(minutes=10)
        auth_states_copy = auth_states.copy()
        for s, data in auth_states_copy.items():
            if data['created_at'] < cutoff:
                del auth_states[s]

        auth_url = twitter_service.get_authorization_url(state)

        return jsonify({
            'authorization_url': auth_url,
            'state': state
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@bp.route('/twitter/callback', methods=['POST'])
def twitter_callback():
    """Handle Twitter OAuth callback."""
    try:
        data = request.get_json()
        code = data.get('code')
        state = data.get('state')

        if not code or not state:
            return jsonify({'error': 'Missing code or state'}), 400

        # Verify state (CSRF protection)
        if state not in auth_states:
            return jsonify({'error': 'Invalid state token'}), 400

        # Remove used state
        del auth_states[state]

        twitter_service = TwitterService()

        # Exchange code for token
        token_data = twitter_service.exchange_code_for_token(code)
        access_token = token_data['access_token']
        refresh_token = token_data.get('refresh_token')
        expires_in = token_data.get('expires_in', 7200)

        # Get user profile
        profile_data = twitter_service.get_user_profile(access_token)

        # Check if user exists
        user = User.query.filter_by(twitter_id=profile_data['twitter_id']).first()

        if user:
            # Update existing user
            user.username = profile_data['username']
            user.display_name = profile_data['display_name']
            user.bio = profile_data['bio']
            user.profile_image_url = profile_data['profile_image_url']
            user.followers_count = profile_data['followers_count']
            user.following_count = profile_data['following_count']
            user.tweet_count = profile_data['tweet_count']
            user.verified = profile_data['verified']
            user.access_token = access_token
            user.refresh_token = refresh_token
            user.token_expires_at = datetime.utcnow() + timedelta(seconds=expires_in)
            user.updated_at = datetime.utcnow()
        else:
            # Create new user
            user = User(
                twitter_id=profile_data['twitter_id'],
                username=profile_data['username'],
                display_name=profile_data['display_name'],
                bio=profile_data['bio'],
                profile_image_url=profile_data['profile_image_url'],
                followers_count=profile_data['followers_count'],
                following_count=profile_data['following_count'],
                tweet_count=profile_data['tweet_count'],
                verified=profile_data['verified'],
                access_token=access_token,
                refresh_token=refresh_token,
                token_expires_at=datetime.utcnow() + timedelta(seconds=expires_in)
            )
            db.session.add(user)

        db.session.commit()

        # Create JWT token for our app
        jwt_token = create_access_token(identity=str(user.id))

        return jsonify({
            'token': jwt_token,
            'user': user.to_dict()
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@bp.route('/logout', methods=['POST'])
def logout():
    """Logout user (client should delete token)."""
    return jsonify({'message': 'Logged out successfully'}), 200
