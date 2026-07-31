"""Availability heuristics for the doctor recommendation engine."""

from typing import Any


class AvailabilityChecker:
    """Translate doctor availability metadata into a simple availability score."""

    @staticmethod
    def score(availability: str | None) -> float:
        """Return a normalized availability score between 0 and 1."""
        if not availability:
            return 0.3
        value = availability.lower()
        if "today" in value or "available" in value:
            return 1.0
        if "tomorrow" in value:
            return 0.8
        if "week" in value:
            return 0.6
        return 0.4
