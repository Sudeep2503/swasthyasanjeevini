"""Application factory for the MediPilot AI backend.

This module creates the Flask application, initializes extensions, registers
blueprints, and wires the global error-handling layer.
"""

import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

from flasgger import Swagger
from flask import Flask

from config import Config
from app.extensions import bcrypt, cors, db, jwt
from middleware.auth import jwt_error_handler
from middleware.error_handler import register_error_handlers
from middleware.request_context import RequestContextMiddleware
from middleware.security_headers import SecurityHeadersMiddleware
from middleware.validation import RequestValidationMiddleware
from routes.ai import ai_bp
from routes.auth import auth_bp
from routes.health import health_bp

import models  # noqa: F401  # Register ORM models for Flask-SQLAlchemy.


def create_app(config_class=Config):
    """Create and configure a Flask application instance."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    if app.config.get("ENV") == "production" and app.config.get("DEBUG"):
        raise ValueError("Debug mode must be disabled in production")

    if not app.config.get("SECRET_KEY") or app.config.get("SECRET_KEY") in {"change-this-secret", "replace-with-production-secret"}:
        raise ValueError("SECRET_KEY must be set to a secure value")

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

    # Register middleware hooks.
    app.before_request(RequestContextMiddleware.before_request)
    app.after_request(SecurityHeadersMiddleware.apply)
    app.after_request(RequestContextMiddleware.after_request)

    # Register OpenAPI / Swagger UI.
    Swagger(app, template_file=app.config["SWAGGER_TEMPLATE_FILE"])

    # Configure production-safe logging.
    configure_logging(app)

    # Register application blueprints.
    app.register_blueprint(health_bp, url_prefix="")
    app.register_blueprint(auth_bp, url_prefix="/api/v1/auth")
    app.register_blueprint(ai_bp, url_prefix="/api/v1/ai")

    from routes.appointment_routes import appointment_bp
    from routes.doctors import doctor_bp
    from routes.doctor_copilot_routes import doctor_copilot_bp
    from routes.emergency_routes import emergency_bp
    from routes.health_memory_routes import health_memory_bp
    from routes.health_passport_routes import health_passport_bp

    app.register_blueprint(appointment_bp, url_prefix="/api/v1/appointments")
    app.register_blueprint(doctor_bp, url_prefix="/api/v1/doctors")
    app.register_blueprint(doctor_copilot_bp, url_prefix="/api/v1/doctor-copilot")
    app.register_blueprint(health_memory_bp, url_prefix="/api/v1/health-memory")
    app.register_blueprint(emergency_bp, url_prefix="/api/v1/emergency")
    app.register_blueprint(health_passport_bp, url_prefix="/api/v1/passport")

    # Register global error handlers.
    register_error_handlers(app)

    # Register JWT error handlers.
    app.register_error_handler(401, jwt_error_handler)

    @app.before_request
    def enforce_request_validation():
        response = RequestValidationMiddleware.validate_json_request()
        if response is not None:
            return response

    @app.before_request
    def attach_user_context():
        from flask import g
        from flask_jwt_extended import get_jwt_identity

        try:
            identity = get_jwt_identity()
        except Exception:
            identity = None
        if identity is not None:
            g.user_id = identity

    return app


def configure_logging(app):
    """Set up rotating application, error, access, and AI log handlers."""
    log_folder = Path(app.config["LOG_FOLDER"])
    log_folder.mkdir(parents=True, exist_ok=True)

    formatter = logging.Formatter("%(asctime)s %(levelname)s %(name)s %(message)s")

    app_logger = logging.getLogger("medipilot.app")
    app_logger.handlers.clear()
    app_logger.setLevel(logging.INFO)
    app_logger.propagate = False

    app_handler = RotatingFileHandler(log_folder / "app.log", maxBytes=5 * 1024 * 1024, backupCount=5)
    app_handler.setLevel(logging.INFO)
    app_handler.setFormatter(formatter)
    app_logger.addHandler(app_handler)

    error_handler = RotatingFileHandler(log_folder / "errors.log", maxBytes=5 * 1024 * 1024, backupCount=5)
    error_handler.setLevel(logging.ERROR)
    error_handler.setFormatter(formatter)
    app_logger.addHandler(error_handler)

    access_logger = logging.getLogger("medipilot.access")
    access_logger.handlers.clear()
    access_logger.setLevel(logging.INFO)
    access_logger.propagate = False
    access_handler = RotatingFileHandler(log_folder / "access.log", maxBytes=5 * 1024 * 1024, backupCount=5)
    access_handler.setLevel(logging.INFO)
    access_handler.setFormatter(formatter)
    access_logger.addHandler(access_handler)

    ai_logger = logging.getLogger("medipilot.ai")
    ai_logger.handlers.clear()
    ai_logger.setLevel(logging.INFO)
    ai_logger.propagate = False
    ai_handler = RotatingFileHandler(log_folder / "ai.log", maxBytes=5 * 1024 * 1024, backupCount=5)
    ai_handler.setLevel(logging.INFO)
    ai_handler.setFormatter(formatter)
    ai_logger.addHandler(ai_handler)

    app.logger.handlers.clear()
    app.logger.addHandler(app_handler)
    app.logger.setLevel(logging.INFO)
    app.logger.propagate = False
