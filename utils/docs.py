"""Developer-experience helpers for API documentation and platform metadata."""

from __future__ import annotations

from flask import current_app


def get_api_metadata() -> dict[str, object]:
    """Return platform metadata for docs and health endpoints."""
    return {
        "service": "MediPilot AI",
        "version": "1.0",
        "environment": current_app.config.get("ENV", "development"),
        "api_prefix": current_app.config.get("API_VERSION_PREFIX", "/api/v1"),
    }
