"""Shared Flask extension instances for the MediPilot AI project."""

from flask_bcrypt import Bcrypt
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_sqlalchemy import SQLAlchemy


# SQLAlchemy ORM instance used by models and initialization utilities.
db = SQLAlchemy()

# JWT manager for authentication and authorization flows.
jwt = JWTManager()

# CORS configuration instance for cross-origin requests.
cors = CORS()

# Password hashing extension used by authentication services.
bcrypt = Bcrypt()
