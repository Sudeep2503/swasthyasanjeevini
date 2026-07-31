"""Global error handlers for the Flask application.

This module centralizes consistent JSON responses for common exceptions and
unexpected server errors.
"""

from utils.response import error_response


def register_error_handlers(app):
    """Register exception handlers on the Flask application."""

    @app.errorhandler(400)
    def handle_bad_request(error):
        return error_response("Bad request", status=400)

    @app.errorhandler(401)
    def handle_unauthorized(error):
        return error_response("Unauthorized", status=401)

    @app.errorhandler(403)
    def handle_forbidden(error):
        return error_response("Forbidden", status=403)

    @app.errorhandler(404)
    def handle_not_found(error):
        return error_response("Resource not found", status=404)

    @app.errorhandler(405)
    def handle_method_not_allowed(error):
        return error_response("Method not allowed", status=405)

    @app.errorhandler(409)
    def handle_conflict(error):
        return error_response("Conflict", status=409)

    @app.errorhandler(422)
    def handle_unprocessable_entity(error):
        return error_response("Unprocessable entity", status=422)

    @app.errorhandler(429)
    def handle_too_many_requests(error):
        return error_response("Too many requests", status=429)

    @app.errorhandler(500)
    def handle_internal_server_error(error):
        app.logger.exception("Unhandled server error")
        return error_response("Internal server error", status=500)
