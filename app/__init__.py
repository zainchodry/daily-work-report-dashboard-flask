from flask import Flask
import os
from flask_login import LoginManager, current_user
from config import Config
from app.extenshions import db
from app.models import User


login_manager = LoginManager()


def create_app():
    app = Flask(__name__, template_folder=os.path.abspath('templates'))
    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)

    # 🔒 Flask-Login configuration
    login_manager.login_view = "auth.login"  # Redirect unauthorized users here
    login_manager.login_message = "Please log in to access this page."
    login_manager.login_message_category = "warning"
    login_manager.session_protection = "strong"

    # User loader for login sessions
    @login_manager.user_loader
    def user_loader(user_id):
        return User.query.get(int(user_id))

    # Make current_user available in templates
    @app.context_processor
    def inject_user():
        return dict(current_user=current_user)

    # Import blueprints
    from app.routes.auth import auth
    from app.routes.routes import main

    app.register_blueprint(auth)
    app.register_blueprint(main)

    # Create tables if not exist
    with app.app_context():
        db.create_all()

    return app
