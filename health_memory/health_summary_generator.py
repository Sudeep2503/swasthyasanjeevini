"""Generate AI-ready summaries from the patient's health memory."""

from typing import Any


class HealthSummaryGenerator:
    """Compose a compact narrative summary for downstream AI workflows."""

    @staticmethod
    def build_summary(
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
        """Create a human-readable summary from available health context."""
        conditions = ", ".join(item.disease for item in medical_histories[:3]) or "no known chronic conditions"
        meds = ", ".join(item.medicine_name for item in medications if getattr(item, "currently_taking", True)) or "No current medications"
        allergies_text = ", ".join(item.allergy_name for item in allergies) if allergies else "No known allergies"
        vaccination_text = "Vaccinations are up to date" if vaccinations else "Vaccination history is incomplete"
        latest_analysis_text = (
            f"Latest AI analysis indicates {getattr(latest_analysis, 'risk_level', 'unknown')} risk."
            if latest_analysis
            else "Latest AI analysis is unavailable."
        )
        appointment_text = (
            f"Last appointment completed on {latest_appointment.appointment_date}." if latest_appointment else "No recent appointment found."
        )

        return (
            f"Patient has {conditions}. "
            f"Currently taking {meds}. "
            f"Latest AI analysis indicates {latest_analysis_text}. "
            f"No known allergies: {allergies_text}. "
            f"{appointment_text} "
            f"{vaccination_text}."
        )
