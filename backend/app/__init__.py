from flask import Flask, jsonify
from config import Config
from app.extensions import db, migrate, login_manager
from app.models import Merchant, Payment, WebhookEvent


@login_manager.user_loader
def login_user(user_id):
    try:
        return db.session.get(Merchant, int(user_id))
    except (TypeError, ValueError):
        return None

def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)

    @login_manager.unauthorized_handler
    def unauthorized():
        return jsonify({
            "error": "Authentication required"
        }), 401

    return app