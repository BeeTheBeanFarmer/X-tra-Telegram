from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime
from app import db
from app.models import User, ReputationScore, UserTrait, TweetAnalysis
from app.services import TwitterService, EthosService, AnalysisService, ScoringService

bp = Blueprint('reputation', __name__, url_prefix='/api/reputation')


@bp.route('/analyze', methods=['POST'])
@jwt_required()
def analyze_user():
    """
    Analyze user's Twitter account and calculate reputation scores.
    This is the main endpoint that orchestrates the entire analysis.
    """
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)

        if not user:
            return jsonify({'error': 'User not found'}), 404

        # Initialize services
        twitter_service = TwitterService()
        ethos_service = EthosService()
        analysis_service = AnalysisService()
        scoring_service = ScoringService()

        # 1. Fetch tweets from Twitter
        tweets = twitter_service.get_user_tweets(
            user.twitter_id,
            user.access_token,
            max_results=100
        )

        if not tweets:
            return jsonify({'error': 'No tweets found to analyze'}), 400

        # 2. Analyze each tweet and store results
        analyzed_tweets = []
        for tweet_data in tweets:
            # Analyze tweet
            analysis_result = analysis_service.analyze_tweet(tweet_data)

            # Check if tweet already analyzed
            existing = TweetAnalysis.query.filter_by(tweet_id=tweet_data['tweet_id']).first()

            if existing:
                # Update existing analysis
                existing.text = tweet_data['text']
                existing.retweet_count = tweet_data['retweet_count']
                existing.reply_count = tweet_data['reply_count']
                existing.like_count = tweet_data['like_count']
                existing.quote_count = tweet_data.get('quote_count', 0)
                existing.is_reply = tweet_data['is_reply']
                existing.is_retweet = tweet_data['is_retweet']
                existing.mentions_count = tweet_data['mentions_count']
                existing.hashtags_count = tweet_data['hashtags_count']
                existing.urls_count = tweet_data['urls_count']
                existing.shill_indicators = analysis_result['shill_indicators']
                existing.seriousness_score = analysis_result['seriousness_score']
                existing.sentiment_score = analysis_result['sentiment_score']
                existing.spam_likelihood = analysis_result['spam_likelihood']
                existing.analyzed_at = datetime.utcnow()
            else:
                # Create new analysis
                tweet_analysis = TweetAnalysis(
                    user_id=user.id,
                    tweet_id=tweet_data['tweet_id'],
                    text=tweet_data['text'],
                    created_at_twitter=datetime.fromisoformat(tweet_data['created_at'].replace('Z', '+00:00')) if tweet_data.get('created_at') else None,
                    retweet_count=tweet_data['retweet_count'],
                    reply_count=tweet_data['reply_count'],
                    like_count=tweet_data['like_count'],
                    quote_count=tweet_data.get('quote_count', 0),
                    is_reply=tweet_data['is_reply'],
                    is_retweet=tweet_data['is_retweet'],
                    mentions_count=tweet_data['mentions_count'],
                    hashtags_count=tweet_data['hashtags_count'],
                    urls_count=tweet_data['urls_count'],
                    shill_indicators=analysis_result['shill_indicators'],
                    seriousness_score=analysis_result['seriousness_score'],
                    sentiment_score=analysis_result['sentiment_score'],
                    spam_likelihood=analysis_result['spam_likelihood']
                )
                db.session.add(tweet_analysis)

            analyzed_tweets.append({**tweet_data, **analysis_result})

        db.session.commit()

        # 3. Aggregate analysis to get overall traits
        aggregated_scores = analysis_service.aggregate_user_analysis(analyzed_tweets)

        # 4. Update user traits
        scoring_service.update_user_traits(user, aggregated_scores)

        # 5. Fetch Ethos reputation score
        try:
            ethos_data = ethos_service.get_reputation_score(user.username)
            if ethos_data:
                # Store or update Ethos score
                ethos_score = ReputationScore.query.filter_by(
                    user_id=user.id,
                    platform='ethos'
                ).first()

                if ethos_score:
                    ethos_score.overall_score = ethos_data['overall_score']
                    ethos_score.credibility_score = ethos_data['credibility_score']
                    ethos_score.activity_score = ethos_data['activity_score']
                    ethos_score.influence_score = ethos_data['influence_score']
                    ethos_score.raw_data = ethos_data['raw_data']
                    ethos_score.fetched_at = datetime.utcnow()
                else:
                    ethos_score = ReputationScore(
                        user_id=user.id,
                        platform='ethos',
                        overall_score=ethos_data['overall_score'],
                        credibility_score=ethos_data['credibility_score'],
                        activity_score=ethos_data['activity_score'],
                        influence_score=ethos_data['influence_score'],
                        raw_data=ethos_data['raw_data']
                    )
                    db.session.add(ethos_score)

                db.session.commit()
        except Exception as e:
            print(f"Warning: Could not fetch Ethos score: {e}")

        # 6. Calculate RepuFi overall score
        scoring_service.create_repufi_score(user)

        # 7. Update last analyzed timestamp
        user.last_analyzed_at = datetime.utcnow()
        db.session.commit()

        return jsonify({
            'message': 'Analysis completed successfully',
            'tweets_analyzed': len(analyzed_tweets),
            'traits': aggregated_scores
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@bp.route('/scores', methods=['GET'])
@jwt_required()
def get_reputation_scores():
    """Get all reputation scores for the authenticated user."""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)

        if not user:
            return jsonify({'error': 'User not found'}), 404

        scores = ReputationScore.query.filter_by(user_id=user.id).all()

        return jsonify({
            'scores': [score.to_dict() for score in scores]
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@bp.route('/scores/<username>', methods=['GET'])
def get_user_reputation_scores(username):
    """Get reputation scores for any user by username (public endpoint)."""
    try:
        user = User.query.filter_by(username=username).first()

        if not user:
            return jsonify({'error': 'User not found'}), 404

        scores = ReputationScore.query.filter_by(user_id=user.id).all()

        return jsonify({
            'user': user.to_dict(),
            'scores': [score.to_dict() for score in scores]
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@bp.route('/traits', methods=['GET'])
@jwt_required()
def get_user_traits():
    """Get all traits for the authenticated user."""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)

        if not user:
            return jsonify({'error': 'User not found'}), 404

        traits = UserTrait.query.filter_by(user_id=user.id).all()

        return jsonify({
            'traits': [trait.to_dict() for trait in traits]
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@bp.route('/traits/<username>', methods=['GET'])
def get_user_traits_by_username(username):
    """Get traits for any user by username (public endpoint)."""
    try:
        user = User.query.filter_by(username=username).first()

        if not user:
            return jsonify({'error': 'User not found'}), 404

        traits = UserTrait.query.filter_by(user_id=user.id).all()

        return jsonify({
            'user': user.to_dict(),
            'traits': [trait.to_dict() for trait in traits]
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@bp.route('/dashboard', methods=['GET'])
@jwt_required()
def get_dashboard():
    """Get complete dashboard data for authenticated user."""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)

        if not user:
            return jsonify({'error': 'User not found'}), 404

        # Get all data
        scores = ReputationScore.query.filter_by(user_id=user.id).all()
        traits = UserTrait.query.filter_by(user_id=user.id).all()

        # Organize scores by platform
        scores_by_platform = {score.platform: score.to_dict() for score in scores}

        # Organize traits by name
        traits_by_name = {trait.trait_name: trait.to_dict() for trait in traits}

        return jsonify({
            'user': user.to_dict(),
            'reputation_scores': scores_by_platform,
            'traits': traits_by_name,
            'last_analyzed': user.last_analyzed_at.isoformat() if user.last_analyzed_at else None
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@bp.route('/dashboard/<username>', methods=['GET'])
def get_public_dashboard(username):
    """Get public dashboard data for any user."""
    try:
        user = User.query.filter_by(username=username).first()

        if not user:
            return jsonify({'error': 'User not found'}), 404

        # Get all data
        scores = ReputationScore.query.filter_by(user_id=user.id).all()
        traits = UserTrait.query.filter_by(user_id=user.id).all()

        # Organize scores by platform
        scores_by_platform = {score.platform: score.to_dict() for score in scores}

        # Organize traits by name
        traits_by_name = {trait.trait_name: trait.to_dict() for trait in traits}

        return jsonify({
            'user': user.to_dict(),
            'reputation_scores': scores_by_platform,
            'traits': traits_by_name,
            'last_analyzed': user.last_analyzed_at.isoformat() if user.last_analyzed_at else None
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500
