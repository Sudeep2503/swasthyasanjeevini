"""Validate passport access tokens and enforce security rules."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from passport.constants import PASSPORT_STATUS_ACTIVE, PASSPORT_STATUS_EXPIRED, PASSPORT_STATUS_REVOKED


class PassportValidator:
    """Validate token presence, expiry, version, and revocation state."""

    def validate(self, passport: dict[str, Any], token: str) -> dict[str, Any]:
        """Validate the passport token against the local record."""
        if not token:
            return {"valid": False, "reason": "Invalid Token"}
        if passport.get("revoked"):
            return {"valid": False, "reason": "Revoked Passport"}
        if passport.get("status") == PASSPORT_STATUS_REVOKED:
            return {"valid": False, "reason": "Revoked Passport"}
        if passport.get("status") == PASSPORT_STATUS_EXPIRED:
            return {"valid": False, "reason": "Expired Passport"}
        expires_at = passport.get("expires_at")
        if expires_at:
            parsed = datetime.fromisoformat(expires_at)
            if parsed.tzinfo is None:
                parsed = parsed.replace(tzinfo=timezone.utc)
            if parsed < datetime.now(timezone.utc):
                return {"valid": False, "reason": "Expired Passport"}
        if passport.get("version") != "1.0":
            return {"valid": False, "reason": "Invalid Version"}
        return {"valid": True, "reason": "OK"}
