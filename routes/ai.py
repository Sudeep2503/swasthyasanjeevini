"""AI analysis blueprint for clinical reasoning requests."""

from flask import Blueprint, request, current_app
from flask_jwt_extended import get_jwt_identity, jwt_required

from ai.clinical_reasoning import ClinicalReasoningService
from ai.exceptions import AIProcessingError, InvalidAnalysisRequestError
from utils.response import error_response, success_response

ai_bp = Blueprint("ai", __name__)


@ai_bp.post("/analyze")
@jwt_required(optional=True)
def analyze():
    """Analyze symptoms and return a structured AI reasoning response."""
    payload = request.get_json(silent=True) or {}
    identity = get_jwt_identity()
    user_id = int(identity) if identity else None

    try:
        service = ClinicalReasoningService()
        result = service.analyze(payload, user_id)
    except InvalidAnalysisRequestError as exc:
        return error_response(str(exc), status=400)
    except AIProcessingError as exc:
        return error_response(str(exc), status=500)
    except Exception as e:
        current_app.logger.error(f"Analysis request failed: {str(e)}", exc_info=True)
        return error_response(f"Unable to process analysis request: {str(e)}", status=500)

    return success_response("AI analysis completed successfully", data=result, status=200)
