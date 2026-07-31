"""Custom exceptions for the AI clinical reasoning engine."""


class AIProcessingError(Exception):
    """Raised when the clinical reasoning pipeline cannot complete safely."""


class InvalidAnalysisRequestError(Exception):
    """Raised when the analysis request payload is malformed or incomplete."""
