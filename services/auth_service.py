"""Business logic for authentication and user profile management."""

from datetime import datetime, timezone

from sqlalchemy.exc import IntegrityError

from app.extensions import db
from models.user import User
from utils.password_utils import hash_password, verify_password
from utils.validators import is_strong_password, is_valid_email


class AuthService:
    """Service layer for registration, login, profile updates, and password changes."""

    @staticmethod
    def register_user(payload: dict) -> dict:
        """Create a new user after validating the payload and password policy."""
        if not is_valid_email(payload.get("email", "")):
            raise ValueError("Invalid email format")

        if not is_strong_password(payload.get("password", "")):
            raise ValueError("Password does not meet policy")

        existing_user = User.query.filter_by(email=payload["email"].strip().lower()).first()
        if existing_user is not None:
            raise ValueError("Email already registered")

        user = User(
            full_name=payload.get("full_name", "").strip(),
            email=payload.get("email", "").strip().lower(),
            password_hash=hash_password(payload["password"]),
            phone=payload.get("phone"),
        )
        db.session.add(user)
        try:
            db.session.commit()
        except IntegrityError as exc:
            db.session.rollback()
            raise ValueError("Could not create user") from exc

        return {
            "id": user.id,
            "full_name": user.full_name,
            "email": user.email,
            "phone": user.phone,
            "created_at": user.created_at.isoformat(),
        }

    @staticmethod
    def authenticate_user(payload: dict) -> dict:
        """Validate a login payload and return a token payload for the user."""
        user = User.query.filter_by(email=payload.get("email", "").strip().lower()).first()
        if user is None or not verify_password(payload["password"], user.password_hash):
            raise ValueError("Invalid email or password")

        return {
            "user": {
                "id": user.id,
                "full_name": user.full_name,
                "email": user.email,
                "phone": user.phone,
                "created_at": user.created_at.isoformat(),
            }
        }

    @staticmethod
    def get_current_user(user_id: int) -> dict:
        """Fetch the current authenticated user's profile summary."""
        user = User.query.get_or_404(user_id)
        return {
            "id": user.id,
            "full_name": user.full_name,
            "email": user.email,
            "phone": user.phone,
            "age": user.age,
            "gender": user.gender.value if user.gender else None,
            "blood_group": user.blood_group,
            "height": user.height,
            "weight": user.weight,
            "bmi": user.bmi,
            "profile_photo": user.profile_photo,
            "emergency_contact_name": user.emergency_contact_name,
            "emergency_contact_phone": user.emergency_contact_phone,
            "address": user.address,
            "city": user.city,
            "state": user.state,
            "country": user.country,
            "created_at": user.created_at.isoformat(),
        }

    @staticmethod
    def update_profile(user_id: int, payload: dict) -> dict:
        """Update allowed profile fields for the authenticated user."""
        user = User.query.get_or_404(user_id)
        allowed_fields = {
            "full_name",
            "phone",
            "address",
            "height",
            "weight",
            "bmi",
            "emergency_contact_name",
            "emergency_contact_phone",
            "profile_photo",
        }

        for field in allowed_fields:
            if field in payload and payload[field] is not None:
                setattr(user, field, payload[field])

        user.updated_at = datetime.now(timezone.utc)
        db.session.commit()
        return AuthService.get_current_user(user_id)

    @staticmethod
    def change_password(user_id: int, payload: dict) -> None:
        """Update a user's password after checking the current password."""
        user = User.query.get_or_404(user_id)
        if not verify_password(payload["old_password"], user.password_hash):
            raise ValueError("Current password is incorrect")

        if not is_strong_password(payload["new_password"]):
            raise ValueError("Password does not meet policy")

        user.password_hash = hash_password(payload["new_password"])
        user.updated_at = datetime.now(timezone.utc)
        db.session.commit()

    @staticmethod
    def request_password_reset(email: str) -> dict:
        """Create a password reset token payload placeholder for future email integration."""
        user = User.query.filter_by(email=email.strip().lower()).first()
        if user is None:
            raise ValueError("User not found")
        return {
            "user_id": user.id,
            "expires_in_minutes": 15,
            "message": "Reset token generated successfully",
        }

    @staticmethod
    def reset_password(user_id: int, new_password: str) -> None:
        """Reset a user's password to a new hashed value."""
        user = User.query.get_or_404(user_id)
        if not is_strong_password(new_password):
            raise ValueError("Password does not meet policy")
        user.password_hash = hash_password(new_password)
        user.updated_at = datetime.now(timezone.utc)
        db.session.commit()

    @staticmethod
    def update_profile_photo(user_id: int, file_path: str) -> dict:
        """Persist a profile photo path to the authenticated user's record."""
        user = User.query.get_or_404(user_id)
        user.profile_photo = file_path
        user.updated_at = datetime.now(timezone.utc)
        db.session.commit()
        return AuthService.get_current_user(user_id)
