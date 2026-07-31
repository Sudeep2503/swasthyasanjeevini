"""Swagger configuration helpers for the API platform."""

from flasgger import Swagger


def configure_swagger(app):
    """Configure the Swagger UI for production-style API docs."""
    Swagger(app, template_file=app.config["SWAGGER_TEMPLATE_FILE"])
    return app
