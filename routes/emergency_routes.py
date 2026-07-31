"""Blueprint routes for emergency intelligence and triage flows."""

from flask import Blueprint, request
from flask_jwt_extended import get_jwt_identity, jwt_required

from services.emergency_service import EmergencyService
from utils.response import error_response, success_response

emergency_bp = Blueprint("emergency", __name__)


@emergency_bp.post("/analyze")
@jwt_required()
def analyze_emergency():
    """Analyze the current patient context for emergency severity."""
    user_id = int(get_jwt_identity())
    payload = request.get_json(silent=True) or {}
    try:
        data = EmergencyService().analyze_emergency(user_id, payload)
    except ValueError as exc:
        return error_response(str(exc), status=400)
    except Exception as exc:  # pragma: no cover - defensive fallback
        return error_response("Unable to analyze emergency status", status=500)
    return success_response("Emergency analysis completed", data=data, status=200)


@emergency_bp.get("/history")
@jwt_required()
def emergency_history():
    """Return prior emergency events for the authenticated user."""
    user_id = int(get_jwt_identity())
    try:
        data = EmergencyService().get_history(user_id)
    except Exception as exc:  # pragma: no cover - defensive fallback
        return error_response("Unable to retrieve emergency history", status=500)
    return success_response("Emergency history retrieved", data=data, status=200)


@emergency_bp.get("/latest")
@jwt_required()
def latest_emergency():
    """Return the latest emergency assessment for the authenticated user."""
    user_id = int(get_jwt_identity())
    try:
        data = EmergencyService().get_latest(user_id)
    except Exception as exc:  # pragma: no cover - defensive fallback
        return error_response("Unable to retrieve latest emergency event", status=500)
    if not data:
        return error_response("No emergency events found", status=404)
    return success_response("Latest emergency event retrieved", data=data, status=200)


@emergency_bp.post("/resolve/<int:event_id>")
@jwt_required()
def resolve_event(event_id):
    """Resolve an emergency event by id."""
    try:
        data = EmergencyService().resolve_event(event_id)
    except ValueError as exc:
        return error_response(str(exc), status=400)
    except Exception as exc:  # pragma: no cover - defensive fallback
        return error_response("Unable to resolve emergency event", status=500)
    return success_response("Emergency event resolved", data=data, status=200)


@emergency_bp.get("/statistics")
@jwt_required()
def emergency_statistics():
    """Return emergency statistics for the authenticated user."""
    user_id = int(get_jwt_identity())
    try:
        data = EmergencyService().get_statistics(user_id)
    except Exception as exc:  # pragma: no cover - defensive fallback
        return error_response("Unable to retrieve emergency statistics", status=500)
    return success_response("Emergency statistics retrieved", data=data, status=200)
