"""AI analysis blueprint for clinical reasoning requests."""

from flask import Blueprint, request
from flask_jwt_extended import get_jwt_identity, jwt_required

from ai.clinical_reasoning import ClinicalReasoningService
from ai.exceptions import AIProcessingError, InvalidAnalysisRequestError
from utils.response import error_response, success_response

ai_bp = Blueprint("ai", __name__)


@ai_bp.post("/analyze")
@jwt_required()
def analyze():
    """Analyze symptoms and return a structured AI reasoning response."""
    payload = request.get_json(silent=True) or {}
    user_id = int(get_jwt_identity())

    try:
        service = ClinicalReasoningService()
        result = service.analyze(payload, user_id)
    except InvalidAnalysisRequestError as exc:
        return error_response(str(exc), status=400)
    except AIProcessingError as exc:
        return error_response(str(exc), status=500)
    except Exception as exc:  # pragma: no cover - defensive fallback
        return error_response("Unable to process analysis request", status=500)

    return success_response("AI analysis completed successfully", data=result, status=200)
