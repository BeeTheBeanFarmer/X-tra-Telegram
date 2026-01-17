from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from .config import config

db = SQLAlchemy()
migrate = Migrate()
jwt = JWTManager()


def create_app(config_name='development'):
    """Flask application factory."""
    app = Flask(__name__)
    app.config.from_object(config[config_name])

    # Initialize extensions
    CORS(app, resources={r"/api/*": {"origins": "*"}})
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)

    # Register blueprints
    from .routes import auth, reputation, user
    app.register_blueprint(auth.bp)
    app.register_blueprint(reputation.bp)
    app.register_blueprint(user.bp)

    @app.route('/health')
    def health():
        return {'status': 'healthy', 'service': 'RepuFi.io API'}, 200

    return app
