"""Middleware utilities for request ID, timing, and logging context."""

from __future__ import annotations

import logging
import time
import uuid
from typing import Any

from flask import g, request

logger = logging.getLogger(__name__)


class RequestContextMiddleware:
    """Attach a request ID and log metadata for every request."""

    @staticmethod
    def before_request() -> None:
        g.request_id = str(uuid.uuid4())
        g.request_started_at = time.perf_counter()

    @staticmethod
    def after_request(response):
        duration_ms = int((time.perf_counter() - g.get("request_started_at", time.perf_counter())) * 1000)
        logger.info(
            "request_id=%s method=%s path=%s status=%s duration_ms=%s user=%s",
            g.get("request_id", "-"),
            request.method,
            request.path,
            response.status_code,
            duration_ms,
            getattr(g, "user_id", None),
        )
        response.headers["X-Request-ID"] = g.get("request_id", "-")
        return response
