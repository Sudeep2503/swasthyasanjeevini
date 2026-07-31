"""Classify patient data into timeline event types."""

from typing import Any

from health_memory.constants import EVENT_TYPES


class EventClassifier:
    """Map persisted health artifacts to a standardized timeline event type."""

    @staticmethod
    def classify(record: Any, record_type: str) -> tuple[str, str, str]:
        """Return a tuple of (event_type, title, description)."""
        if record_type == "ai_analysis":
            return EVENT_TYPES["ai_analysis"], "AI analysis completed", f"Latest condition: {getattr(record, 'predicted_condition', 'unknown')}"
        if record_type == "medication":
            action = "started" if getattr(record, "currently_taking", True) else "stopped"
            return EVENT_TYPES[f"medication_{action}"], f"Medication {action}", f"{record.medicine_name} was {action}."
        if record_type == "vaccination":
            return EVENT_TYPES["vaccination_taken"], "Vaccination recorded", f"{record.vaccine_name} was recorded."
        if record_type == "lab_report":
            return EVENT_TYPES["lab_report_uploaded"], "Lab report uploaded", f"{record.report_name} uploaded."
        if record_type == "appointment":
            return EVENT_TYPES["appointment_completed"], "Appointment completed", f"Appointment on {record.appointment_date}."
        if record_type == "medical_history":
            return EVENT_TYPES["medical_condition_added"], "Medical condition added", f"{record.disease} recorded."
        if record_type == "allergy":
            return EVENT_TYPES["allergy_added"], "Allergy added", f"{record.allergy_name} recorded."
        if record_type == "nutrition":
            return EVENT_TYPES["nutrition_assessment_updated"], "Nutrition assessment updated", f"Status: {record.nutrition_status}."
        if record_type == "doctor_diagnosis":
            return EVENT_TYPES["doctor_diagnosis"], "Future doctor diagnosis", "Diagnosis recorded for future use."
        return EVENT_TYPES["medical_condition_added"], "Health event", "Health record updated."
