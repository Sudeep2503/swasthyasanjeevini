"""Blueprint routes for the health memory and patient timeline module."""

from flask import Blueprint
from flask_jwt_extended import get_jwt_identity, jwt_required

from services.health_memory_service import HealthMemoryService
from utils.response import error_response, success_response

health_memory_bp = Blueprint("health_memory", __name__)


@health_memory_bp.get("")
@jwt_required()
def get_health_memory():
    """Return the complete patient memory snapshot."""
    user_id = int(get_jwt_identity())
    try:
        data = HealthMemoryService().get_memory(user_id)
    except Exception as exc:  # pragma: no cover - defensive fallback
        return error_response("Unable to retrieve health memory", status=500)
    return success_response("Health memory retrieved", data=data, status=200)


@health_memory_bp.get("/timeline")
@jwt_required()
def get_timeline():
    """Return the chronological health timeline for the authenticated user."""
    user_id = int(get_jwt_identity())
    try:
        data = HealthMemoryService().get_timeline(user_id)
    except Exception as exc:  # pragma: no cover - defensive fallback
        return error_response("Unable to retrieve timeline", status=500)
    return success_response("Health timeline retrieved", data=data, status=200)


@health_memory_bp.get("/summary")
@jwt_required()
def get_summary():
    """Return the AI-ready health summary."""
    user_id = int(get_jwt_identity())
    try:
        data = HealthMemoryService().get_summary(user_id)
    except Exception as exc:  # pragma: no cover - defensive fallback
        return error_response("Unable to retrieve health summary", status=500)
    return success_response("Health summary retrieved", data={"summary": data}, status=200)


@health_memory_bp.get("/score")
@jwt_required()
def get_score():
    """Return health score and contributing factors."""
    user_id = int(get_jwt_identity())
    try:
        data = HealthMemoryService().get_score(user_id)
    except Exception as exc:  # pragma: no cover - defensive fallback
        return error_response("Unable to retrieve health score", status=500)
    return success_response("Health score retrieved", data=data, status=200)


@health_memory_bp.post("/rebuild")
@jwt_required()
def rebuild_timeline():
    """Rebuild the timeline from existing records."""
    user_id = int(get_jwt_identity())
    try:
        data = HealthMemoryService().rebuild_timeline(user_id)
    except Exception as exc:  # pragma: no cover - defensive fallback
        return error_response("Unable to rebuild timeline", status=500)
    return success_response("Health timeline rebuilt", data=data, status=200)
