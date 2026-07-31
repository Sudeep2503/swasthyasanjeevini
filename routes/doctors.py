"""Doctor-related routes for recommendations and discovery."""

from flask import Blueprint, request
from flask_jwt_extended import get_jwt_identity, jwt_required

from services.doctor_recommendation_service import DoctorRecommendationService
from utils.response import error_response, success_response

doctor_bp = Blueprint("doctors", __name__)


@doctor_bp.get("/recommend")
@jwt_required()
def recommend_doctors():
    """Return ranked doctor recommendations derived from the latest AI analysis."""
    user_id = int(get_jwt_identity())
    limit = request.args.get("limit", default=5, type=int)
    service = DoctorRecommendationService()

    try:
        recommendations = service.recommend(user_id=user_id, limit=max(1, min(limit, 10)))
        analysis = service.get_latest_analysis(user_id)
        specialization = None
        if analysis:
            specialization = analysis.suggested_specialization
        payload = service.build_response_payload(
            user_id=user_id,
            analysis_id=analysis.id if analysis else None,
            specialization=specialization,
            recommendations=recommendations,
        )
    except Exception as exc:  # pragma: no cover - defensive fallback
        return error_response("Unable to generate doctor recommendations", status=500)

    return success_response("Doctor recommendations generated successfully", data=payload, status=200)
