"""Generate recommendations for tests and follow-up care."""

from typing import Any


class TestRecommendationBuilder:
    """Create an ordered list of diagnostic and follow-up recommendations."""

    @staticmethod
    def build(payload: dict[str, Any]) -> dict[str, list[str]]:
        """Build the test and follow-up sections for the brief."""
        latest_analysis = payload.get("latest_analysis") or {}
        risk_level = latest_analysis.get("risk_level") or "unknown"
        tests = ["Routine vitals review"]
        followups = ["Schedule a clinical review"]
        if risk_level == "high":
            tests = ["CBC", "Basic metabolic panel", "ECG"]
            followups = ["Urgent doctor review", "Repeat evaluation within 24 hours"]
        return {"tests": tests, "followups": followups}
