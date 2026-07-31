"""Service layer for QR health passport generation, validation, and PDF report access."""

from __future__ import annotations

from typing import Any

from flask import current_app

from passport.access_controller import AccessController
from passport.constants import PASSPORT_STATUS_ACTIVE, PASSPORT_STATUS_REVOKED
from passport.passport_generator import PassportGenerator
from passport.passport_logger import PassportLogger
from passport.passport_serializer import PassportSerializer
from passport.passport_validator import PassportValidator
from passport.pdf_generator import PDFGenerator
from passport.qr_generator import QRGenerator


class HealthPassportService:
    """Coordinate passport generation, validation, revocation, and report creation."""

    def __init__(self) -> None:
        self.generator = PassportGenerator()
        self.qr_generator = QRGenerator()
        self.validator = PassportValidator()
        self.serializer = PassportSerializer()
        self.pdf_generator = PDFGenerator()
        self.logger = PassportLogger()
        self.access_controller = AccessController()
        self._passports: dict[str, dict[str, Any]] = {}

    def generate_passport(self, user_id: int, payload: dict[str, Any]) -> dict[str, Any]:
        """Generate a new passport record and associated access token."""
        if not payload:
            raise ValueError("Missing Health Data")
        passport = self.generator.generate(user_id, payload)
        passport["token"] = self.qr_generator.generate_token(passport)
        passport["passport_id"] = len(self._passports) + 1
        self._passports[passport["token"]] = passport
        self.logger.log("Passport Generated", user_id, passport)
        return self.serializer.serialize(passport)

    def validate_passport(self, token: str) -> dict[str, Any]:
        """Validate the provided token and check state and expiry."""
        passport = self._passports.get(token)
        if not passport:
            return {"valid": False, "reason": "Invalid Token"}
        validation = self.validator.validate(passport, token)
        if validation["valid"]:
            self.logger.log("Passport Validated", passport.get("user_id") or 0, passport)
        return {"valid": validation["valid"], "reason": validation["reason"], "passport": self.serializer.serialize(passport)}

    def regenerate_passport(self, user_id: int, payload: dict[str, Any]) -> dict[str, Any]:
        """Create a new passport and invalidate the previous passport token."""
        if not payload:
            raise ValueError("Missing Health Data")
        previous = None
        for passport in self._passports.values():
            if passport.get("user_id") == user_id and not passport.get("revoked"):
                previous = passport
                break
        if previous:
            previous["revoked"] = True
            previous["status"] = PASSPORT_STATUS_REVOKED
            self.logger.log("Passport Revoked", user_id, previous)
        passport = self.generator.generate(user_id, payload)
        passport["token"] = self.qr_generator.generate_token(passport)
        passport["passport_id"] = len(self._passports) + 1
        self._passports[passport["token"]] = passport
        self.logger.log("Passport Generated", user_id, passport)
        return self.serializer.serialize(passport)

    def get_latest_passport(self, user_id: int) -> dict[str, Any] | None:
        """Return the latest passport for the user."""
        for passport in reversed(list(self._passports.values())):
            if passport.get("user_id") == user_id:
                return self.serializer.serialize(passport)
        return None

    def download_pdf(self, passport_id: int, user_id: int) -> dict[str, Any]:
        """Generate a report payload for PDF download for a valid passport."""
        passport = None
        for item in self._passports.values():
            if item.get("passport_id") == passport_id:
                passport = item
                break
        if not passport:
            raise ValueError("Invalid Token")
        if not self.access_controller.can_access(user_id, passport):
            raise PermissionError("Access denied")
        if passport.get("revoked"):
            raise ValueError("Revoked Passport")
        report = self.pdf_generator.generate(passport)
        self.logger.log("PDF Downloaded", user_id, passport)
        return {"passport_id": passport_id, "report": report, "download_url": f"/api/passport/download-pdf/{passport_id}"}
