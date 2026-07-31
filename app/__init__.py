"""Application factory for the MediPilot AI backend.

This module creates the Flask application, initializes extensions, registers
blueprints, and wires the global error-handling layer.
"""

import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

from flask import Flask

from config import Config
from app.extensions import bcrypt, cors, db, jwt
from middleware.auth import jwt_error_handler
from middleware.error_handler import register_error_handlers
from routes.ai import ai_bp
from routes.auth import auth_bp
from routes.health import health_bp

import models  # noqa: F401  # Register ORM models for Flask-SQLAlchemy.


def create_app(config_class=Config):
    """Create and configure a Flask application instance."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize Flask extensions.
    db.init_app(app)
    jwt.init_app(app)
    cors.init_app(app)
    bcrypt.init_app(app)

    # Ensure critical folders exist before runtime use.
    Path(app.config["UPLOAD_FOLDER"]).mkdir(parents=True, exist_ok=True)
    Path(app.config["LOG_FOLDER"]).mkdir(parents=True, exist_ok=True)

    # Configure structured logging for development and production alike.
    configure_logging(app)

    # Register application blueprints.
    app.register_blueprint(health_bp, url_prefix="/api/health")
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(ai_bp, url_prefix="/api/ai")

    # Register global error handlers.
    register_error_handlers(app)

    # Register JWT error handlers.
    app.register_error_handler(401, jwt_error_handler)

    return app


def configure_logging(app):
    """Set up logging handlers and formatters for the application."""
    log_folder = Path(app.config["LOG_FOLDER"])
    log_folder.mkdir(parents=True, exist_ok=True)

    log_file = log_folder / "medipilot.log"
    handler = RotatingFileHandler(log_file, maxBytes=5 * 1024 * 1024, backupCount=5)
    handler.setLevel(logging.INFO)
    handler.setFormatter(
        logging.Formatter(
            "%(asctime)s %(levelname)s %(name)s %(message)s"
        )
    )

    app.logger.handlers.clear()
    app.logger.addHandler(handler)
    app.logger.setLevel(logging.INFO)
    app.logger.propagate = False
