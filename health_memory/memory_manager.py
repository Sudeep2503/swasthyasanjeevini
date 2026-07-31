"""Coordinate timeline rebuilding and persistence for the health memory module."""

from app.extensions import db
from models.allergy import Allergy
from models.appointment import Appointment
from models.ai_symptom_analysis import AISymptomAnalysis
from models.health_timeline import HealthTimeline
from models.lab_report import LabReport
from models.medical_history import MedicalHistory
from models.medication import Medication
from models.nutrition_assessment import NutritionAssessment
from models.vaccination import Vaccination
from health_memory.timeline_builder import TimelineBuilder


class MemoryManager:
    """Rebuild and maintain a patient's health timeline based on existing data."""

    @staticmethod
    def rebuild_timeline(user_id: int) -> list[HealthTimeline]:
        """Delete stale timeline rows and rebuild from the current records."""
        HealthTimeline.query.filter_by(user_id=user_id).delete()
        db.session.commit()

        records: list[tuple[str, object]] = []
        records.extend([("ai_analysis", item) for item in AISymptomAnalysis.query.filter_by(user_id=user_id).all()])
        records.extend([("medication", item) for item in Medication.query.filter_by(user_id=user_id).all()])
        records.extend([("vaccination", item) for item in Vaccination.query.filter_by(user_id=user_id).all()])
        records.extend([("lab_report", item) for item in LabReport.query.filter_by(user_id=user_id).all()])
        records.extend([("appointment", item) for item in Appointment.query.filter_by(user_id=user_id).all()])
        records.extend([("medical_history", item) for item in MedicalHistory.query.filter_by(user_id=user_id).all()])
        records.extend([("allergy", item) for item in Allergy.query.filter_by(user_id=user_id).all()])
        records.extend([("nutrition", item) for item in NutritionAssessment.query.filter_by(user_id=user_id).all()])

        return TimelineBuilder.build_from_records(user_id=user_id, records=records)
