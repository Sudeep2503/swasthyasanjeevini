"""Generate a QR token payload from a passport record."""

from __future__ import annotations

from typing import Any
from hashlib import sha256


class QRGenerator:
    """Create a QR-safe token payload without embedding medical data."""

    def generate_token(self, passport: dict[str, Any]) -> str:
        """Generate a secure token based on passport metadata only."""
        token_seed = f"{passport['uuid']}|{passport['version']}|{passport['expires_at']}|{passport['patient_reference']}"
        return sha256(token_seed.encode("utf-8")).hexdigest()
