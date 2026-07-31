"""Generate human-readable explanations for doctor recommendations."""

from typing import Any


class ExplanationGenerator:
    """Build a concise explanation for each ranked doctor recommendation."""

    @staticmethod
    def build_explanation(doctor: Any, score: float, specialization: str | None) -> str:
        """Create an explanation string based on doctor properties and ranking."""
        specialization_text = f"for {specialization}" if specialization else ""
        return (
            f"{doctor.name} is a {doctor.specialization} specialist {specialization_text} "
            f"with {doctor.years_of_experience or 0} years of experience and a {score:.0f}/100 recommendation score."
        )
