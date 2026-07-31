"""Rank doctors using a weighted scoring model."""

from typing import Any

from recommendation_engine.constants import MAX_SCORE, MIN_SCORE, WEIGHTS


class Ranker:
    """Compute a transparent recommendation score from doctor attributes."""

    @staticmethod
    def score_doctor(doctor: Any, specialization_match: float, confidence: float) -> float:
        """Return a normalized score between 0 and 100."""
        rating_score = (doctor.rating or 0) / 5.0
        experience_score = min((doctor.years_of_experience or 0) / 20.0, 1.0)
        availability_score = getattr(doctor, "availability_score", 0.3)
        location_score = 1.0 if getattr(doctor, "location_score", 1.0) else 0.8
        consultation_fee_score = 1.0 if (doctor.consultation_fee or 0) <= 1000 else 0.8

        total = (
            specialization_match * WEIGHTS["specialization_match"]
            + rating_score * WEIGHTS["rating"]
            + experience_score * WEIGHTS["experience"]
            + availability_score * WEIGHTS["availability"]
            + location_score * WEIGHTS["location"]
            + consultation_fee_score * WEIGHTS["consultation_fee"]
            + confidence * WEIGHTS["confidence_adjustment"]
        )

        return round(max(MIN_SCORE, min(MAX_SCORE, total * MAX_SCORE)))
