"""Generate a concise risk summary section for the doctor brief."""

from typing import Any


class RiskSummaryGenerator:
    """Summarize the current risk profile for clinicians."""

    @staticmethod
    def build(payload: dict[str, Any]) -> str:
        """Return a risk summary string based on the latest analysis."""
        latest_analysis = payload.get("latest_analysis") or {}
        risk_level = latest_analysis.get("risk_level") or "unknown"
        return f"Current risk level is {risk_level}. Review details carefully and escalate if symptoms worsen."
