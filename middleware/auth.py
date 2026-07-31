"""Authentication middleware helpers for protecting routes and handling JWT errors."""

from flask_jwt_extended import verify_jwt_in_request

from utils.response import error_response


def auth_required(fn):
    """Decorator that enforces JWT authentication for a route."""

    def wrapper(*args, **kwargs):
        try:
            verify_jwt_in_request()
        except Exception as exc:
            return error_response("Authentication required", status=401)
        return fn(*args, **kwargs)

    wrapper.__name__ = fn.__name__
    return wrapper


def jwt_error_handler(error):
    """Handle JWT-specific errors with a consistent API payload."""
    if getattr(error, "name", "") == "ExpiredSignatureError":
        return error_response("Token has expired", status=401)
    if getattr(error, "name", "") == "InvalidTokenError":
        return error_response("Invalid token", status=401)
    return error_response("Token error", status=401)
