"""Google Gemini provider implementation."""

import os
import time
from typing import Any

import requests
from dotenv import load_dotenv

from ai.providers.ai_logger import AILogger
from ai.providers.base_provider import BaseProvider
from ai.providers.exceptions import (
    ProviderConfigurationError,
    ProviderResponseError,
    ProviderTimeoutError,
    ProviderUnavailableError,
)
from ai.providers.output_parser import OutputParser


load_dotenv()


class GeminiProvider(BaseProvider):
    """A Gemini-backed provider that returns structured JSON response data."""

    def __init__(self, model_name: str | None = None, timeout: int = 30):
        self.api_key = os.getenv("GOOGLE_API_KEY")
        self.model_name = model_name or os.getenv("GEMINI_MODEL", "gemini-flash-latest")
        self.timeout = timeout
        if not self.api_key:
            raise ProviderConfigurationError("GOOGLE_API_KEY is not configured")

    def generate_response(self, prompt: str) -> dict[str, Any]:
        """Send the supplied prompt to Gemini and return parsed structured JSON."""
        started_at = time.time()
        AILogger.log_event(
            "provider_request_started",
            provider="gemini",
            model=self.model_name,
            prompt_length=len(prompt),
        )

        try:
            response = requests.post(
                "https://generativelanguage.googleapis.com/v1beta/models/"
                f"{self.model_name}:generateContent?key={self.api_key}",
                json={
                    "contents": [{"parts": [{"text": prompt}]}],
                    "generationConfig": {"responseMimeType": "application/json"},
                },
                timeout=self.timeout,
            )
            response.raise_for_status()
        except requests.Timeout as exc:
            AILogger.log_event("provider_timeout", provider="gemini", error=str(exc))
            raise ProviderTimeoutError("Gemini request timed out") from exc
        except requests.RequestException as exc:
            error_details = exc.response.text if hasattr(exc, "response") and exc.response is not None else str(exc)
            AILogger.log_event("provider_unavailable", provider="gemini", error=error_details)
            raise ProviderUnavailableError(f"Gemini provider unavailable: {error_details}") from exc

        try:
            payload = response.json()
            candidates = payload.get("candidates") or []
            if not candidates:
                raise ProviderResponseError("Gemini returned no candidates")

            content = candidates[0].get("content", {})
            parts = content.get("parts") or []
            if not parts:
                raise ProviderResponseError("Gemini returned no content parts")

            text = None
            for part in parts:
                if isinstance(part, dict) and isinstance(part.get("text"), str):
                    text = part["text"]
                    break
            if text is None:
                raise ProviderResponseError("Gemini returned an empty text response")
        except (KeyError, IndexError, TypeError, AttributeError) as exc:
            AILogger.log_event("provider_invalid_response", provider="gemini", error=str(exc))
            raise ProviderResponseError("Gemini returned an invalid response") from exc

        try:
            parsed = OutputParser.parse(text)
        except ProviderResponseError as exc:
            AILogger.log_event("provider_parse_failed", provider="gemini", error=str(exc))
            raise

        elapsed_ms = round((time.time() - started_at) * 1000, 2)
        AILogger.log_event(
            "provider_request_completed",
            provider="gemini",
            model=self.model_name,
            response_time_ms=elapsed_ms,
            response_keys=list(parsed.keys()),
        )
        return parsed

    def health_check(self) -> bool:
        """Check whether the provider can be initialized using configured credentials."""
        return bool(self.api_key)

    def get_model_name(self) -> str:
        """Return the configured Gemini model name."""
        return self.model_name
