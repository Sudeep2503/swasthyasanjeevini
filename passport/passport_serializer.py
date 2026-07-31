"""Serialize passport content for API responses and PDF generation."""

from __future__ import annotations

from typing import Any


class PassportSerializer:
    """Create a JSON-friendly representation of a passport."""

    def serialize(self, passport: dict[str, Any]) -> dict[str, Any]:
        """Serialize the passport record for API responses."""
        return {
            "passport_id": passport.get("passport_id"),
            "uuid": passport.get("uuid"),
            "version": passport.get("version"),
            "status": passport.get("status"),
            "created_at": passport.get("created_at"),
            "expires_at": passport.get("expires_at"),
            "revoked": passport.get("revoked"),
            "patient_reference": passport.get("patient_reference"),
            "token": passport.get("token"),
        }
