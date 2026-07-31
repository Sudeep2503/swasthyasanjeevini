"""Standardized API response helpers for authentication and user routes."""

from datetime import datetime, timezone

from flask import g, jsonify


def success_response(message: str, data=None, status: int = 200):
    """Return a standardized success payload for API responses."""
    payload = {
        "success": True,
        "message": message,
        "data": data,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "request_id": g.get("request_id", "-"),
    }
    return jsonify(payload), status


def error_response(message: str, errors=None, status: int = 400):
    """Return a standardized error payload for API responses."""
    payload = {
        "success": False,
        "message": message,
        "errors": errors,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "request_id": g.get("request_id", "-"),
    }
    return jsonify(payload), status
