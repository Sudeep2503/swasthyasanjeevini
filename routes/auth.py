"""Authentication blueprint for registration, login, token refresh, and profile management."""

from flask import Blueprint, current_app, request
from flask_jwt_extended import get_jwt_identity, jwt_required

from middleware.auth import auth_required
from schemas.auth import LoginSchema, PasswordSchema, ProfileSchema, RegistrationSchema
from services.auth_service import AuthService
from utils.file_upload import save_upload
from utils.jwt_utils import build_tokens
from utils.response import error_response, success_response


auth_bp = Blueprint("auth", __name__)


@auth_bp.post("/register")
def register():
    """Register a new user account."""
    schema = RegistrationSchema()
    payload = request.get_json(silent=True) or {}
    errors = schema.validate(payload)
    if errors:
        return error_response("Validation failed", errors=errors, status=400)

    try:
        user_data = AuthService.register_user(payload)
    except ValueError as exc:
        return error_response(str(exc), status=400)

    return success_response("User registered successfully", data=user_data, status=201)


@auth_bp.post("/login")
def login():
    """Authenticate a user and issue JWT tokens."""
    schema = LoginSchema()
    payload = request.get_json(silent=True) or {}
    errors = schema.validate(payload)
    if errors:
        return error_response("Validation failed", errors=errors, status=400)

    try:
        auth_result = AuthService.authenticate_user(payload)
    except ValueError as exc:
        return error_response(str(exc), status=401)

    access_token, refresh_token = build_tokens(str(auth_result["user"]["id"]))
    return success_response(
        "Login successful",
        data={
            "access_token": access_token,
            "refresh_token": refresh_token,
            "user": auth_result["user"],
        },
        status=200,
    )


@auth_bp.post("/refresh")
@jwt_required(refresh=True)
def refresh():
    """Issue a new access token from a valid refresh token."""
    identity = get_jwt_identity()
    access_token, _ = build_tokens(identity)
    return success_response("Token refreshed successfully", data={"access_token": access_token}, status=200)


@auth_bp.post("/logout")
@jwt_required()
def logout():
    """Placeholder logout endpoint for future JWT blocklisting support."""
    return success_response("Logout successful", data={}, status=200)


@auth_bp.get("/me")
@auth_required
@jwt_required()
def current_user():
    """Return the profile information for the authenticated user."""
    user_id = int(get_jwt_identity())
    return success_response("Profile fetched successfully", data=AuthService.get_current_user(user_id), status=200)


@auth_bp.put("/profile")
@auth_required
@jwt_required()
def update_profile():
    """Update the current user's profile fields."""
    schema = ProfileSchema()
    payload = request.get_json(silent=True) or {}
    errors = schema.validate(payload)
    if errors:
        return error_response("Validation failed", errors=errors, status=400)

    user_id = int(get_jwt_identity())
    data = AuthService.update_profile(user_id, payload)
    return success_response("Profile updated successfully", data=data, status=200)


@auth_bp.put("/change-password")
@auth_required
@jwt_required()
def change_password():
    """Change the current user's password."""
    schema = PasswordSchema()
    payload = request.get_json(silent=True) or {}
    errors = schema.validate(payload)
    if errors:
        return error_response("Validation failed", errors=errors, status=400)

    user_id = int(get_jwt_identity())
    try:
        AuthService.change_password(user_id, payload)
    except ValueError as exc:
        return error_response(str(exc), status=400)

    return success_response("Password changed successfully", data={}, status=200)


@auth_bp.post("/forgot-password")
def forgot_password():
    """Generate a reset-token placeholder for a user password reset flow."""
    email = (request.get_json(silent=True) or {}).get("email")
    if not email:
        return error_response("Email is required", status=400)

    try:
        result = AuthService.request_password_reset(email)
    except ValueError as exc:
        return error_response(str(exc), status=400)

    return success_response("Password reset request processed", data=result, status=200)


@auth_bp.post("/reset-password")
def reset_password():
    """Reset a password using a placeholder token flow."""
    payload = request.get_json(silent=True) or {}
    user_id = payload.get("user_id")
    new_password = payload.get("new_password")
    if not user_id or not new_password:
        return error_response("User ID and new password are required", status=400)

    try:
        AuthService.reset_password(user_id, new_password)
    except ValueError as exc:
        return error_response(str(exc), status=400)

    return success_response("Password reset successfully", data={}, status=200)


@auth_bp.post("/upload-photo")
@auth_required
@jwt_required()
def upload_photo():
    """Upload and store a profile photo for the authenticated user."""
    if "file" not in request.files:
        return error_response("No file provided", status=400)

    file_storage = request.files["file"]
    try:
        saved_path = save_upload(file_storage, current_app.config["UPLOAD_FOLDER"])
    except ValueError as exc:
        return error_response(str(exc), status=400)

    user_id = int(get_jwt_identity())
    user = AuthService.update_profile_photo(user_id, saved_path)
    return success_response("Profile photo uploaded successfully", data={"file_path": saved_path, "user": user}, status=200)
