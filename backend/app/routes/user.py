from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import User

bp = Blueprint('user', __name__, url_prefix='/api/user')


@bp.route('/me', methods=['GET'])
@jwt_required()
def get_current_user():
    """Get current authenticated user's information."""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)

        if not user:
            return jsonify({'error': 'User not found'}), 404

        return jsonify({
            'user': user.to_dict()
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@bp.route('/<username>', methods=['GET'])
def get_user_by_username():
    """Get user information by username."""
    try:
        username = request.view_args.get('username')
        user = User.query.filter_by(username=username).first()

        if not user:
            return jsonify({'error': 'User not found'}), 404

        # Public profile (don't include sensitive data)
        return jsonify({
            'user': user.to_dict()
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@bp.route('/me/stats', methods=['GET'])
@jwt_required()
def get_user_stats():
    """Get detailed statistics for current user."""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)

        if not user:
            return jsonify({'error': 'User not found'}), 404

        # Get counts
        reputation_count = len(user.reputation_scores)
        traits_count = len(user.traits)
        tweets_analyzed = len(user.tweet_analyses)

        return jsonify({
            'reputation_scores_count': reputation_count,
            'traits_count': traits_count,
            'tweets_analyzed': tweets_analyzed,
            'last_analyzed': user.last_analyzed_at.isoformat() if user.last_analyzed_at else None,
            'account_age_days': (user.updated_at - user.created_at).days if user.created_at else 0
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500
