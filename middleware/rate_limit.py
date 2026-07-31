"""Rate-limiting hooks for the API platform."""

from __future__ import annotations

from typing import Any


class RateLimitMiddleware:
    """Prepare a future-ready limiter that can be wired to Flask-Limiter."""

    def __init__(self) -> None:
        self._store: dict[str, int] = {}

    def allow(self, key: str, limit: int = 60) -> bool:
        """Allow or reject requests based on a simple in-memory counter."""
        current = self._store.get(key, 0) + 1
        self._store[key] = current
        return current <= limit
