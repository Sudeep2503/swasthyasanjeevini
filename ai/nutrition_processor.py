"""Collect nutrition assessment context for the AI reasoning pipeline."""

from models.nutrition_assessment import NutritionAssessment


class NutritionProcessor:
    """Fetch the latest nutrition assessment for the user."""

    @staticmethod
    def fetch(user_id: int) -> dict:
        """Return a normalized nutrition context for the user."""
        assessment = NutritionAssessment.query.filter_by(user_id=user_id).order_by(NutritionAssessment.id.desc()).first()
        if assessment is None:
            return {"status": "not_available", "details": []}
        return {
            "bmi": assessment.bmi,
            "nutrition_status": assessment.nutrition_status.value if assessment.nutrition_status else None,
            "deficiencies": assessment.deficiencies,
            "recommended_foods": assessment.recommended_foods,
            "recommended_water_intake": assessment.recommended_water_intake,
            "recommendation": assessment.recommendation,
        }
