"""Health check blueprint for service readiness and diagnostics."""

from flask import Blueprint, jsonify


health_bp = Blueprint("health", __name__)


@health_bp.get("/")
def health_check():
    """Return a lightweight readiness response."""
    return jsonify({"status": "ok", "service": "MediPilot AI"}), 200
