"""Entrypoint for running the MediPilot AI Flask backend."""

from app import create_app


app = create_app()


if __name__ == "__main__":
    app.run(host=app.config["HOST"], port=app.config["PORT"], debug=app.config["DEBUG"])
