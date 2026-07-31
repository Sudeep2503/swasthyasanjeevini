"""Service layer for doctor copilot and consultation-brief generation."""

from typing import Any

from flask import has_app_context

from app.extensions import db
from doctor_copilot.brief_builder import BriefBuilder
from doctor_copilot.brief_logger import BriefLogger
from doctor_copilot.clinical_summary_generator import ClinicalSummaryGenerator
from doctor_copilot.consultation_preparer import ConsultationPreparer
from doctor_copilot.risk_summary_generator import RiskSummaryGenerator
from doctor_copilot.test_recommendation_builder import TestRecommendationBuilder
from models.doctor_brief import DoctorBrief


class DoctorCopilotService:
    """Orchestrate doctor brief generation using the doctor-copilot engine package."""

    def generate_brief(self, user_id: int, payload: dict[str, Any]) -> dict[str, Any]:
        """Create a doctor brief payload and persist it to the acoustic DoctorBrief model."""
        sections = ConsultationPreparer.prepare(payload)
        sections["patient_summary"] = ClinicalSummaryGenerator.build(payload)
        sections["risk_summary"] = RiskSummaryGenerator.build(payload)
        recommendations = TestRecommendationBuilder.build(payload)
        sections["suggested_tests"] = recommendations["tests"]
        sections["suggested_followups"] = recommendations["followups"]

        brief = BriefBuilder.build(payload, sections)
        try:
            if has_app_context():
                doctor_brief = DoctorBrief(
                    user_id=user_id,
                    appointment_id=payload.get("appointment_id"),
                    summary=brief.get("patient_summary"),
                    suggested_tests=brief.get("suggested_tests"),
                    medicines=brief.get("current_medications"),
                    nutrition_notes=[brief.get("nutrition_summary")],
                    doctor_notes=brief.get("doctor_preparation_notes"),
                    pdf_path=None,
                    qr_code_path=None,
                )
                db.session.add(doctor_brief)
                db.session.commit()
                brief["brief_id"] = doctor_brief.id
            else:
                brief["brief_id"] = None
        except Exception:
            if has_app_context():
                db.session.rollback()
            brief["brief_id"] = None

        BriefLogger.log_generation(payload, brief)
        return brief
