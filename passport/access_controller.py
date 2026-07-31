"""Access control hooks for future hospital-system and staff integration."""

from __future__ import annotations

from typing import Any


class AccessController:
    """Prepare a future-ready access policy layer for authenticated staff use."""

    def can_access(self, user_id: int, passport: dict[str, Any], *, role: str | None = None) -> bool:
        """Allow access for any authenticated user for now, with room for role-based checks later."""
        if not user_id:
            return False
        return True
