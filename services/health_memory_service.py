"""Service layer for the health memory and patient timeline module."""

from datetime import datetime, timezone
from time import perf_counter
from typing import Any

from app.extensions import db
from health_memory.health_score_engine import HealthScoreEngine
from health_memory.health_summary_generator import HealthSummaryGenerator
from health_memory.memory_manager import MemoryManager
from health_memory.timeline_logger import TimelineLogger
from models.allergy import Allergy
from models.appointment import Appointment
from models.ai_symptom_analysis import AISymptomAnalysis
from models.lab_report import LabReport
from models.medical_history import MedicalHistory
from models.medication import Medication
from models.nutrition_assessment import NutritionAssessment
from models.vaccination import Vaccination
from models.health_timeline import HealthTimeline


class HealthMemoryService:
    """Coordinate timeline rebuilds, summary generation, and health scoring."""

    def __init__(self) -> None:
        self.memory_manager = MemoryManager()
        self.summary_generator = HealthSummaryGenerator()
        self.score_engine = HealthScoreEngine()
        self.logger = TimelineLogger()

    def build_summary(
        self,
        user_id: int,
        medical_histories: list[Any],
        medications: list[Any],
        allergies: list[Any],
        vaccinations: list[Any],
        lab_reports: list[Any],
        nutrition_assessments: list[Any],
        latest_analysis: Any = None,
        latest_appointment: Any = None,
    ) -> str:
        """Build an AI-ready health summary for a user."""
        return self.summary_generator.build_summary(
            user_id=user_id,
            medical_histories=medical_histories,
            medications=medications,
            allergies=allergies,
            vaccinations=vaccinations,
            lab_reports=lab_reports,
            nutrition_assessments=nutrition_assessments,
            latest_analysis=latest_analysis,
            latest_appointment=latest_appointment,
        )

    def get_memory(self, user_id: int) -> dict[str, Any]:
        """Return the complete patient memory snapshot for the user."""
        start = perf_counter()
        timelines = HealthTimeline.query.filter_by(user_id=user_id).order_by(HealthTimeline.event_date.desc()).all()
        medical_histories = MedicalHistory.query.filter_by(user_id=user_id).all()
        medications = Medication.query.filter_by(user_id=user_id).all()
        allergies = Allergy.query.filter_by(user_id=user_id).all()
        vaccinations = Vaccination.query.filter_by(user_id=user_id).all()
        lab_reports = LabReport.query.filter_by(user_id=user_id).all()
        nutrition_assessments = NutritionAssessment.query.filter_by(user_id=user_id).all()
        latest_analysis = (
            AISymptomAnalysis.query.filter_by(user_id=user_id)
            .order_by(AISymptomAnalysis.created_at.desc())
            .first()
        )
        latest_appointment = (
            Appointment.query.filter_by(user_id=user_id)
            .order_by(Appointment.appointment_date.desc(), Appointment.appointment_time.desc())
            .first()
        )
        summary = self.summary_generator.build_summary(
            user_id=user_id,
            medical_histories=medical_histories,
            medications=medications,
            allergies=allergies,
            vaccinations=vaccinations,
            lab_reports=lab_reports,
            nutrition_assessments=nutrition_assessments,
            latest_analysis=latest_analysis,
            latest_appointment=latest_appointment,
        )
        score, category, factors = self.score_engine.calculate_score(
            medical_histories=medical_histories,
            latest_analysis=latest_analysis,
            vaccinations=vaccinations,
            nutrition_assessments=nutrition_assessments,
        )
        processing_time_ms = int((perf_counter() - start) * 1000)
        self.logger.build_log("Health Memory Generated", user_id, processing_time_ms)
        return {
            "user_id": user_id,
            "timeline": [self._serialize_timeline_event(item) for item in timelines],
            "summary": summary,
            "health_score": score,
            "health_category": category,
            "score_factors": factors,
        }

    def get_timeline(self, user_id: int) -> list[dict[str, Any]]:
        """Return the timeline events ordered by date."""
        events = HealthTimeline.query.filter_by(user_id=user_id).order_by(HealthTimeline.event_date.desc()).all()
        return [self._serialize_timeline_event(item) for item in events]

    def get_summary(self, user_id: int) -> str:
        """Return the AI-ready health summary."""
        medical_histories = MedicalHistory.query.filter_by(user_id=user_id).all()
        medications = Medication.query.filter_by(user_id=user_id).all()
        allergies = Allergy.query.filter_by(user_id=user_id).all()
        vaccinations = Vaccination.query.filter_by(user_id=user_id).all()
        lab_reports = LabReport.query.filter_by(user_id=user_id).all()
        nutrition_assessments = NutritionAssessment.query.filter_by(user_id=user_id).all()
        latest_analysis = (
            AISymptomAnalysis.query.filter_by(user_id=user_id)
            .order_by(AISymptomAnalysis.created_at.desc())
            .first()
        )
        latest_appointment = (
            Appointment.query.filter_by(user_id=user_id)
            .order_by(Appointment.appointment_date.desc(), Appointment.appointment_time.desc())
            .first()
        )
        self.logger.build_log("Summary Generated", user_id)
        return self.summary_generator.build_summary(
            user_id=user_id,
            medical_histories=medical_histories,
            medications=medications,
            allergies=allergies,
            vaccinations=vaccinations,
            lab_reports=lab_reports,
            nutrition_assessments=nutrition_assessments,
            latest_analysis=latest_analysis,
            latest_appointment=latest_appointment,
        )

    def get_score(self, user_id: int) -> dict[str, Any]:
        """Return the user's health score and contributing factors."""
        medical_histories = MedicalHistory.query.filter_by(user_id=user_id).all()
        latest_analysis = (
            AISymptomAnalysis.query.filter_by(user_id=user_id)
            .order_by(AISymptomAnalysis.created_at.desc())
            .first()
        )
        vaccinations = Vaccination.query.filter_by(user_id=user_id).all()
        nutrition_assessments = NutritionAssessment.query.filter_by(user_id=user_id).all()
        score, category, factors = self.score_engine.calculate_score(
            medical_histories=medical_histories,
            latest_analysis=latest_analysis,
            vaccinations=vaccinations,
            nutrition_assessments=nutrition_assessments,
        )
        self.logger.build_log("Health Score Calculated", user_id)
        return {"health_score": score, "health_category": category, "score_factors": factors}

    def rebuild_timeline(self, user_id: int) -> list[dict[str, Any]]:
        """Rebuild the timeline from existing database records."""
        start = perf_counter()
        events = self.memory_manager.rebuild_timeline(user_id=user_id)
        processing_time_ms = int((perf_counter() - start) * 1000)
        self.logger.build_log("Timeline Rebuilt", user_id, processing_time_ms)
        return [self._serialize_timeline_event(item) for item in events]

    def _serialize_timeline_event(self, event: HealthTimeline) -> dict[str, Any]:
        """Serialize a health timeline event to a JSON-friendly structure."""
        return {
            "id": event.id,
            "user_id": event.user_id,
            "event_type": event.event_type,
            "event_title": event.event_title,
            "event_description": event.event_description,
            "event_date": str(event.event_date),
        }
