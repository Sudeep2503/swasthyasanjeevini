"""Map AI-selected specialization hints to the doctor specialization taxonomy."""

from typing import Any

from recommendation_engine.constants import SPECIALIZATION_ALIASES


class SpecializationMapper:
    """Normalize the specialization string from AI analysis into a doctor taxonomy."""

    @staticmethod
    def map_specialization(value: str | None) -> str | None:
        """Return the normalized specialization or None when no mapping exists."""
        if not value:
            return None
        normalized = value.strip().lower()
        return SPECIALIZATION_ALIASES.get(normalized, value.strip().title())
