"""Factory for selecting the appropriate AI provider implementation."""

import os

from ai.providers.base_provider import BaseProvider
from ai.providers.exceptions import ProviderConfigurationError
from ai.providers.gemini_provider import GeminiProvider


class ProviderFactory:
    """Instantiate the configured provider without changing the service layer."""

    @staticmethod
    def create_provider(provider_name: str | None = None) -> BaseProvider:
        """Return a provider instance based on the configured provider name."""
        provider_name = (provider_name or os.getenv("AI_PROVIDER", "gemini")).strip().lower()

        if provider_name == "gemini":
            return GeminiProvider()

        raise ProviderConfigurationError(f"Unsupported provider: {provider_name}")
