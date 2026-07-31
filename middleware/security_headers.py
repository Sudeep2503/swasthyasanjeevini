"""Security header middleware for API responses."""

from __future__ import annotations


class SecurityHeadersMiddleware:
    """Attach standard security headers to each response."""

    @staticmethod
    def apply(response):
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Content-Security-Policy"] = "default-src 'self'"
        response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
        response.headers["Referrer-Policy"] = "same-origin"
        return response
