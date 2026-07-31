"""Routes for AI doctor copilot and doctor brief generation."""

from flask import Blueprint, jsonify, request

from services.doctor_copilot_service import DoctorCopilotService

doctor_copilot_bp = Blueprint("doctor_copilot", __name__, url_prefix="/api/doctor-copilot")
service = DoctorCopilotService()


@doctor_copilot_bp.route("/brief", methods=["POST"])
def generate_brief():
    """Generate a consultation brief for a patient appointment."""
    payload = request.get_json(silent=True) or {}
    user_id = payload.get("user_id") or 1
    result = service.generate_brief(user_id=user_id, payload=payload)
    return jsonify({"success": True, "data": result})
