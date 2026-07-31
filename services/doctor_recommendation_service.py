"""Service for generating doctor recommendations from AI symptom analysis."""

from typing import Any

from models.ai_symptom_analysis import AISymptomAnalysis
from models.doctor import Doctor
from recommendation_engine.availability_checker import AvailabilityChecker
from recommendation_engine.doctor_matcher import DoctorMatcher
from recommendation_engine.explanation_generator import ExplanationGenerator
from recommendation_engine.ranker import Ranker
from recommendation_engine.specialization_mapper import SpecializationMapper


class DoctorRecommendationService:
    """Generate explainable doctor recommendations based on the latest AI analysis."""

    def __init__(self) -> None:
        self.mapper = SpecializationMapper()
        self.matcher = DoctorMatcher()
        self.availability_checker = AvailabilityChecker()
        self.ranker = Ranker()
        self.explanation_generator = ExplanationGenerator()

    def get_latest_analysis(self, user_id: int) -> AISymptomAnalysis | None:
        """Fetch the latest AI analysis entry for the user."""
        return (
            AISymptomAnalysis.query.filter_by(user_id=user_id)
            .order_by(AISymptomAnalysis.created_at.desc())
            .first()
        )

    def recommend(self, user_id: int, limit: int = 5) -> list[dict[str, Any]]:
        """Build a ranked list of doctor recommendations for the user."""
        analysis = self.get_latest_analysis(user_id)
        if not analysis:
            return []

        specialization = self.mapper.map_specialization(analysis.suggested_specialization)
        city = None
        if hasattr(analysis, "city"):
            city = analysis.city

        candidates = self.matcher.find_candidates(specialization=specialization, city=city, limit=limit * 3)
        if not candidates:
            return []

        recommendations: list[dict[str, Any]] = []
        for doctor in candidates:
            availability_score = self.availability_checker.score(doctor.availability)
            setattr(doctor, "availability_score", availability_score)
            setattr(doctor, "location_score", 1.0)
            confidence = analysis.confidence_score or 0.5
            score = self.ranker.score_doctor(
                doctor=doctor,
                specialization_match=1.0 if specialization and specialization.lower() in (doctor.specialization or "").lower() else 0.7,
                confidence=confidence,
            )
            recommendations.append(
                {
                    "doctor_id": doctor.id,
                    "name": doctor.full_name,
                    "specialization": doctor.specialization,
                    "hospital": doctor.hospital,
                    "rating": float(doctor.rating or 0),
                    "years_of_experience": doctor.years_of_experience,
                    "consultation_fee": float(doctor.consultation_fee or 0),
                    "city": doctor.city,
                    "state": doctor.state,
                    "availability": doctor.availability,
                    "score": score,
                    "explanation": self.explanation_generator.build_explanation(doctor, score, specialization),
                }
            )

        recommendations.sort(key=lambda item: item["score"], reverse=True)
        return recommendations[:limit]

    def build_response_payload(self, user_id: int, analysis_id: int, specialization: str | None, recommendations: list[dict[str, Any]]) -> dict[str, Any]:
        """Wrap recommendations in a structured response payload."""
        return {
            "user_id": user_id,
            "analysis_id": analysis_id,
            "requested_specialization": specialization,
            "recommendation_count": len(recommendations),
            "recommendations": recommendations,
        }
