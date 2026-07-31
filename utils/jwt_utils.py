"""Helpers for JWT creation and token metadata."""

from flask_jwt_extended import create_access_token, create_refresh_token


def build_tokens(identity: str, additional_claims=None):
    """Create access and refresh JWTs for an authenticated user."""
    access_token = create_access_token(identity=identity, additional_claims=additional_claims or {})
    refresh_token = create_refresh_token(identity=identity, additional_claims=additional_claims or {})
    return access_token, refresh_token
