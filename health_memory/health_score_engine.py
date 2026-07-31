"""Compute a configurable health score for the patient."""

from typing import Any

from health_memory.constants import HEALTH_SCORE_WEIGHTS


class HealthScoreEngine:
    """Derive a 0-100 health score from patient health factors."""

    @staticmethod
    def calculate_score(
        medical_histories: list[Any],
        latest_analysis: Any = None,
        vaccinations: list[Any] | None = None,
        nutrition_assessments: list[Any] | None = None,
        recent_events: int = 0,
        hospital_visits: int = 0,
    ) -> tuple[int, str, dict[str, Any]]:
        """Return the health score, category, and contributing breakdown."""
        chronic_penalty = min(len(medical_histories) * 8, 40)
        risk_penalty = 0
        if latest_analysis and getattr(latest_analysis, "risk_level", None):
            risk_penalty = {"low": 0, "medium": 10, "high": 20, "critical": 30}.get(str(latest_analysis.risk_level).lower(), 0)
        vaccination_score = 100 if vaccinations else 60
        nutrition_score = 100 if nutrition_assessments else 70
        recent_event_penalty = min(recent_events * 2, 20)
        hospital_penalty = min(hospital_visits * 5, 20)

        total_score = max(0, min(100, 100 - chronic_penalty - risk_penalty - (100 - vaccination_score) * 0.15 - (100 - nutrition_score) * 0.15 - recent_event_penalty - hospital_penalty))
        if total_score >= 85:
            category = "Excellent"
        elif total_score >= 70:
            category = "Good"
        elif total_score >= 50:
            category = "Fair"
        elif total_score >= 30:
            category = "Needs Attention"
        else:
            category = "Critical"

        factors = {
            "chronic_diseases": len(medical_histories),
            "risk_penalty": risk_penalty,
            "vaccination_score": vaccination_score,
            "nutrition_score": nutrition_score,
            "recent_event_penalty": recent_event_penalty,
            "hospital_penalty": hospital_penalty,
        }
        return int(total_score), category, factors
