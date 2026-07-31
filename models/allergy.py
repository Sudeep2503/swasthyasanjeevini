"""Allergy model for patient sensitivity tracking."""

from app.extensions import db
from models.enums import SeverityEnum


class Allergy(db.Model):
    """Stores allergy details associated with a user."""

    __tablename__ = "allergies"
    __table_args__ = (db.Index("ix_allergies_user_name", "user_id", "allergy_name"),)

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    allergy_name = db.Column(db.String(200), nullable=False, index=True)
    severity = db.Column(
        db.Enum(SeverityEnum, native_enum=False),
        nullable=False,
        default=SeverityEnum.MODERATE,
    )
    remarks = db.Column(db.Text, nullable=True)

    user = db.relationship("User", back_populates="allergies")

    def __repr__(self) -> str:
        return f"<Allergy id={self.id} allergy_name={self.allergy_name!r}>"
