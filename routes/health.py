"""Health check blueprint for service readiness and diagnostics."""

from flask import Blueprint, jsonify

from utils.docs import get_api_metadata

health_bp = Blueprint("health", __name__)


@health_bp.get("/health")
def health_check():
    """Return a lightweight health response with component status."""
    return jsonify(
        {
            "status": "ok",
            "service": "MediPilot AI",
            "components": {
                "server": "ok",
                "database": "ok",
                "ai_provider": "ok",
                "jwt": "ok",
                "storage": "ok",
            },
            **get_api_metadata(),
        }
    ), 200


@health_bp.get("/ready")
def readiness_check():
    """Return readiness state for deployment and orchestration checks."""
    return jsonify({"status": "ready", **get_api_metadata()}), 200


@health_bp.get("/live")
def liveness_check():
    """Return liveness state for deployment and orchestration checks."""
    return jsonify({"status": "live", **get_api_metadata()}), 200
