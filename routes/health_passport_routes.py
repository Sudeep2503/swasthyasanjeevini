"""Blueprint routes for QR health passport generation, validation, and PDF download."""

from flask import Blueprint, request
from flask_jwt_extended import get_jwt_identity, jwt_required

from services.health_passport_service import HealthPassportService
from utils.response import error_response, success_response

health_passport_bp = Blueprint("health_passport", __name__)


@health_passport_bp.post("/generate")
@jwt_required()
def generate_passport():
    """Generate a secure health passport for the authenticated user."""
    user_id = int(get_jwt_identity())
    payload = request.get_json(silent=True) or {}
    try:
        data = HealthPassportService().generate_passport(user_id=user_id, payload=payload)
    except ValueError as exc:
        return error_response(str(exc), status=400)
    except Exception as exc:  # pragma: no cover - defensive fallback
        return error_response("Unable to generate passport", status=500)
    return success_response("Passport generated", data=data, status=200)


@health_passport_bp.get("/latest")
@jwt_required()
def latest_passport():
    """Return the latest passport for the authenticated user."""
    user_id = int(get_jwt_identity())
    try:
        data = HealthPassportService().get_latest_passport(user_id)
    except Exception as exc:  # pragma: no cover - defensive fallback
        return error_response("Unable to retrieve passport", status=500)
    if not data:
        return error_response("No passport found", status=404)
    return success_response("Latest passport retrieved", data=data, status=200)


@health_passport_bp.post("/validate")
@jwt_required()
def validate_passport():
    """Validate a passport token from a QR scan."""
    payload = request.get_json(silent=True) or {}
    token = payload.get("token")
    try:
        data = HealthPassportService().validate_passport(token)
    except Exception as exc:  # pragma: no cover - defensive fallback
        return error_response("Unable to validate passport", status=500)
    if not data.get("valid"):
        return error_response(data.get("reason", "Invalid Token"), status=400)
    return success_response("Passport validated", data=data, status=200)


@health_passport_bp.get("/download-pdf/<int:passport_id>")
@jwt_required()
def download_pdf(passport_id):
    """Create a downloadable PDF report payload for a passport."""
    user_id = int(get_jwt_identity())
    try:
        data = HealthPassportService().download_pdf(passport_id, user_id)
    except ValueError as exc:
        return error_response(str(exc), status=400)
    except PermissionError as exc:
        return error_response(str(exc), status=403)
    except Exception as exc:  # pragma: no cover - defensive fallback
        return error_response("Unable to download PDF", status=500)
    return success_response("PDF report generated", data=data, status=200)


@health_passport_bp.post("/regenerate")
@jwt_required()
def regenerate_passport():
    """Generate a fresh passport and invalidate the previous one."""
    user_id = int(get_jwt_identity())
    payload = request.get_json(silent=True) or {}
    try:
        data = HealthPassportService().regenerate_passport(user_id=user_id, payload=payload)
    except ValueError as exc:
        return error_response(str(exc), status=400)
    except Exception as exc:  # pragma: no cover - defensive fallback
        return error_response("Unable to regenerate passport", status=500)
    return success_response("Passport regenerated", data=data, status=200)
