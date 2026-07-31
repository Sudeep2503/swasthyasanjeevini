"""Exceptions raised by the AI provider layer."""


class ProviderError(Exception):
    """Base exception for provider-related failures."""


class ProviderConfigurationError(ProviderError):
    """Raised when a provider is misconfigured or lacks required settings."""


class ProviderTimeoutError(ProviderError):
    """Raised when a provider request exceeds its allowed timeout."""


class ProviderResponseError(ProviderError):
    """Raised when a provider returns an invalid or malformed response."""


class ProviderUnavailableError(ProviderError):
    """Raised when the provider cannot be reached."""
