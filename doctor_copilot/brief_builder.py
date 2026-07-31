"""Build a structured consultation brief payload from patient context."""

from typing import Any

from doctor_copilot.constants import DEFAULT_AI_CONFIDENCE


class BriefBuilder:
    """Assemble the consulting brief data structure for the doctor."""

    @staticmethod
    def build(payload: dict[str, Any], sections: dict[str, Any]) -> dict[str, Any]:
        """Create the final brief payload from the prepared sections."""
        latest_analysis = payload.get("latest_analysis") or {}
        return {
            "brief_id": None,
            "generated_at": "now",
            "patient_summary": sections.get("patient_summary", "Patient summary unavailable."),
            "chief_complaint": sections.get("chief_complaint", "No chief complaint provided."),
            "medical_history_summary": sections.get("medical_history_summary", "No medical history available."),
            "current_medications": sections.get("current_medications", []),
            "known_allergies": sections.get("known_allergies", []),
            "nutrition_summary": sections.get("nutrition_summary", "No nutrition assessment available."),
            "latest_ai_findings": sections.get("latest_ai_findings", "No AI findings available."),
            "risk_summary": sections.get("risk_summary", "No risk summary available."),
            "suggested_tests": sections.get("suggested_tests", []),
            "suggested_followups": sections.get("suggested_followups", []),
            "recent_emergency_events": sections.get("recent_emergency_events", []),
            "health_score": sections.get("health_score", 0),
            "ai_confidence": sections.get("ai_confidence", DEFAULT_AI_CONFIDENCE),
            "clinical_notes": sections.get("clinical_notes", "No additional clinical notes."),
            "doctor_preparation_notes": sections.get("doctor_preparation_notes", "Prepare for a structured clinical review."),
            "future_pdf_ready": True,
            "future_qr_ready": True,
            "recommended_specialization": sections.get("recommended_specialization", "General Physician"),
            "ai_explanation": latest_analysis.get("ai_explanation") or "No explanation provided by the AI engine.",
        }
