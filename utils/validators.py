"""Validation helpers for authentication flows and input normalization."""

import re


EMAIL_PATTERN = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")
PASSWORD_PATTERN = re.compile(
    r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[^A-Za-z0-9]).{8,}$"
)


def is_valid_email(email: str) -> bool:
    """Return True when the supplied email address matches a basic format."""
    return bool(EMAIL_PATTERN.fullmatch(email or ""))


def is_strong_password(password: str) -> bool:
    """Return True when the password meets the platform policy."""
    return bool(PASSWORD_PATTERN.fullmatch(password or ""))
