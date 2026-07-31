"""Marshmallow schemas for authentication and user profile flows."""

from marshmallow import Schema, ValidationError, fields, validate, validates, validates_schema


class RegistrationSchema(Schema):
    """Schema for user registration payloads."""

    full_name = fields.String(required=True, validate=validate.Length(min=2, max=150))
    email = fields.Email(required=True)
    password = fields.String(required=True, validate=validate.Length(min=8))
    confirm_password = fields.String(required=True, validate=validate.Length(min=8))
    phone = fields.String(load_default=None, validate=validate.Length(max=20))

    @validates_schema
    def validate_password_confirmation(self, data, **kwargs):
        if data.get("password") != data.get("confirm_password"):
            raise ValidationError("Passwords do not match", "confirm_password")


class LoginSchema(Schema):
    """Schema for login payloads."""

    email = fields.Email(required=True)
    password = fields.String(required=True, validate=validate.Length(min=1))


class ProfileSchema(Schema):
    """Schema for updating user profile fields."""

    full_name = fields.String(load_default=None, validate=validate.Length(min=2, max=150))
    phone = fields.String(load_default=None, validate=validate.Length(max=20))
    address = fields.String(load_default=None)
    height = fields.Float(load_default=None)
    weight = fields.Float(load_default=None)
    bmi = fields.Float(load_default=None)
    emergency_contact_name = fields.String(load_default=None, validate=validate.Length(max=150))
    emergency_contact_phone = fields.String(load_default=None, validate=validate.Length(max=20))
    profile_photo = fields.String(load_default=None, validate=validate.Length(max=500))


class PasswordSchema(Schema):
    """Schema for password change payloads."""

    old_password = fields.String(required=True, validate=validate.Length(min=1))
    new_password = fields.String(required=True, validate=validate.Length(min=8))
    confirm_password = fields.String(required=True, validate=validate.Length(min=8))

    @validates_schema
    def validate_password_confirmation(self, data, **kwargs):
        if data.get("new_password") != data.get("confirm_password"):
            raise ValidationError("Passwords do not match", "confirm_password")
