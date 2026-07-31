"""Generate passport payloads and metadata for secure health access."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any
from uuid import uuid4

from passport.constants import PASSPORT_STATUS_ACTIVE, PASSPORT_VERSION


class PassportGenerator:
    """Create the core passport record and token payload."""

    def generate(self, user_id: int, payload: dict[str, Any]) -> dict[str, Any]:
        """Create a new passport object with a secure access token payload."""
        now = datetime.now(timezone.utc)
        expires_at = now + timedelta(seconds=60 * 60 * 24 * 7)
        token = str(uuid4())
        return {
            "passport_id": None,
            "uuid": str(uuid4()),
            "version": PASSPORT_VERSION,
            "status": PASSPORT_STATUS_ACTIVE,
            "created_at": now.isoformat(),
            "expires_at": expires_at.isoformat(),
            "token": token,
            "user_id": user_id,
            "payload": payload,
            "revoked": False,
            "patient_reference": payload.get("patient_profile", {}).get("name") or f"user-{user_id}",
        }
