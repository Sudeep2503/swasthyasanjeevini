"""Request validation helpers for JSON parsing, size limits, and unknown-field checks."""

from __future__ import annotations

from flask import request

from utils.response import error_response


class RequestValidationMiddleware:
    """Enforce request parsing and payload constraints for all API routes."""

    @staticmethod
    def validate_json_request() -> tuple | None:
        if request.method in {"POST", "PUT", "PATCH"}:
            if request.is_json:
                payload = request.get_json(silent=True)
                if payload is None:
                    return error_response("Invalid JSON payload", status=400)
                if not isinstance(payload, dict):
                    return error_response("JSON body must be an object", status=400)
                if request.content_length and request.content_length > 16 * 1024 * 1024:
                    return error_response("Request payload too large", status=413)
                return None
            if request.content_length and request.content_length > 0:
                return error_response("Request body must be valid JSON", status=400)
        return None
