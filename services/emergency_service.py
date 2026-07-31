"""Service layer for emergency intelligence and triage workflows."""

from datetime import datetime
from time import perf_counter
from typing import Any

from flask import current_app

from app.extensions import db
from emergency_engine.alert_generator import AlertGenerator
from emergency_engine.emergency_contact_manager import EmergencyContactManager
from emergency_engine.emergency_logger import EmergencyLogger
from emergency_engine.hospital_recommender import HospitalRecommender
from emergency_engine.triage_engine import TriageEngine
from models.emergency_event import EmergencyEvent
from models.enums import EmergencyStatusEnum, SeverityEnum


class EmergencyService:
    """Coordinate emergency analysis, event persistence, history, and resolution."""

    def __init__(self) -> None:
        self.triage_engine = TriageEngine()
        self.hospital_recommender = HospitalRecommender()
        self.contact_manager = EmergencyContactManager()
        self.alert_generator = AlertGenerator()
        self.logger = EmergencyLogger()

    def analyze_emergency(self, user_id: int, payload: dict[str, Any]) -> dict[str, Any]:
        """Analyze emergency status and persist an emergency event when needed."""
        if not payload.get("latest_analysis"):
            raise ValueError("Missing AI analysis")

        start = perf_counter()
        assessment = self.triage_engine.evaluate(payload)
        hospital_recommendation = self.hospital_recommender.recommend(payload)
        contact_payload = self.contact_manager.build_contact_payload(user_id, payload.get("emergency_contacts") or [])
        alert = self.alert_generator.build_alert(assessment, hospital_recommendation, contact_payload)

        if assessment["emergency_detected"]:
            severity = SeverityEnum.CRITICAL if assessment["triage_level"] == "Level 1" else SeverityEnum.HIGH
            emergency_event = EmergencyEvent(
                user_id=user_id,
                emergency_type=payload.get("latest_analysis", {}).get("predicted_condition") or "Emergency Analysis",
                severity=severity,
                nearest_hospital=hospital_recommendation.get("recommended_hospital"),
                ambulance_requested=alert["ambulance_recommended"],
                emergency_status=EmergencyStatusEnum.OPEN,
                location=payload.get("location") or "Unknown",
            )
            try:
                db.session.add(emergency_event)
                db.session.commit()
            except Exception:
                if current_app:
                    db.session.rollback()
                pass
            self.logger.build_log("Emergency Detected", user_id, triage_level=assessment["triage_level"])
        else:
            self.logger.build_log("Emergency Analysis Completed", user_id, triage_level=assessment["triage_level"])

        processing_time_ms = int((perf_counter() - start) * 1000)
        self.logger.build_log("Emergency Analysis Started", user_id, processing_time_ms, assessment["triage_level"])
        return alert

    def get_history(self, user_id: int) -> list[dict[str, Any]]:
        """Return emergency events for the user."""
        events = EmergencyEvent.query.filter_by(user_id=user_id).order_by(EmergencyEvent.created_at.desc()).all()
        return [self._serialize_event(item) for item in events]

    def get_latest(self, user_id: int) -> dict[str, Any] | None:
        """Return the latest emergency event for the user."""
        event = EmergencyEvent.query.filter_by(user_id=user_id).order_by(EmergencyEvent.created_at.desc()).first()
        if not event:
            return None
        return self._serialize_event(event)

    def resolve_event(self, event_id: int) -> dict[str, Any]:
        """Resolve an emergency event by id."""
        event = EmergencyEvent.query.get(event_id)
        if not event:
            raise ValueError("Emergency event not found")
        event.emergency_status = EmergencyStatusEnum.RESOLVED
        db.session.commit()
        self.logger.build_log("Resolved Events", event.user_id)
        return self._serialize_event(event)

    def get_statistics(self, user_id: int) -> dict[str, Any]:
        """Return basic emergency statistics for the user."""
        events = EmergencyEvent.query.filter_by(user_id=user_id).all()
        return {
            "total_events": len(events),
            "resolved_events": sum(1 for event in events if event.emergency_status == EmergencyStatusEnum.RESOLVED),
            "open_events": sum(1 for event in events if event.emergency_status == EmergencyStatusEnum.OPEN),
            "critical_events": sum(1 for event in events if event.severity == SeverityEnum.CRITICAL),
        }

    def _serialize_event(self, event: EmergencyEvent) -> dict[str, Any]:
        """Serialize the emergency event model to a JSON-friendly dictionary."""
        return {
            "id": event.id,
            "user_id": event.user_id,
            "emergency_type": event.emergency_type,
            "severity": event.severity.value if hasattr(event.severity, "value") else event.severity,
            "nearest_hospital": event.nearest_hospital,
            "ambulance_requested": event.ambulance_requested,
            "emergency_status": event.emergency_status.value if hasattr(event.emergency_status, "value") else event.emergency_status,
            "created_at": str(event.created_at),
        }
