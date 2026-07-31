"""Abstract base class for all AI providers."""

from abc import ABC, abstractmethod
from typing import Any


class BaseProvider(ABC):
    """Shared contract for every AI provider implementation."""

    @abstractmethod
    def generate_response(self, prompt: str) -> dict[str, Any]:
        """Generate a structured response for the supplied prompt."""

    @abstractmethod
    def health_check(self) -> bool:
        """Return True when the provider is healthy and reachable."""

    @abstractmethod
    def get_model_name(self) -> str:
        """Return the configured model identifier for the provider."""
