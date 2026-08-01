"""Parse and validate provider responses into the internal schema."""

import json
from typing import Any

from ai.providers.exceptions import ProviderResponseError


class OutputParser:
    """Validate and normalize provider output into a consistent JSON structure."""

    @staticmethod
    def parse(response_text: str) -> dict[str, Any]:
        """Parse JSON text and validate the expected output contract."""
        if not isinstance(response_text, str):
            raise ProviderResponseError("Provider returned a non-string response")

        cleaned_text = response_text.strip()
        if cleaned_text.startswith("```") and cleaned_text.endswith("```"):
            cleaned_text = cleaned_text.strip("`\n")
            if cleaned_text.startswith("json"):
                cleaned_text = cleaned_text[4:].strip()

        try:
            data = json.loads(cleaned_text)
        except json.JSONDecodeError as exc:
            raise ProviderResponseError("Provider returned invalid JSON") from exc

        required_keys = {
            "possible_conditions",
            "risk_level",
            "confidence_score",
            "recommended_specialization",
            "recommended_tests",
            "emergency_detected",
            "explanation",
        }
        if not isinstance(data, dict):
            raise ProviderResponseError("Provider returned an unexpected payload")
        missing = required_keys.difference(data.keys())
        if missing:
            raise ProviderResponseError(f"Provider response missing keys: {sorted(missing)}")

        if not isinstance(data.get("possible_conditions"), list):
            raise ProviderResponseError("possible_conditions must be a list")
        if not isinstance(data.get("recommended_tests"), list):
            raise ProviderResponseError("recommended_tests must be a list")
        if not isinstance(data.get("emergency_detected"), bool):
            raise ProviderResponseError("emergency_detected must be a boolean")
        if not isinstance(data.get("confidence_score"), (int, float)):
            raise ProviderResponseError("confidence_score must be numeric")

        return data
