"""Doctor model for MediPilot AI.

This model stores physician profiles and professional metadata used in
scheduling and recommendation features.
"""

from datetime import datetime, timezone

from app.extensions import db


class Doctor(db.Model):
    """Represents a licensed medical professional."""

    __tablename__ = "doctors"
    __table_args__ = (
        db.Index("ix_doctors_specialization", "specialization"),
        db.Index("ix_doctors_city", "city"),
    )

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    full_name = db.Column(db.String(150), nullable=False, index=True)
    specialization = db.Column(db.String(150), nullable=False, index=True)
    qualification = db.Column(db.String(250), nullable=True)
    hospital = db.Column(db.String(250), nullable=True)
    years_of_experience = db.Column(db.Integer, nullable=True)
    consultation_fee = db.Column(db.Numeric(10, 2), nullable=True)
    rating = db.Column(db.Float, nullable=True)
    availability = db.Column(db.Text, nullable=True)
    city = db.Column(db.String(100), nullable=True, index=True)
    state = db.Column(db.String(100), nullable=True)
    profile_photo = db.Column(db.String(500), nullable=True)
    created_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    appointments = db.relationship(
        "Appointment",
        back_populates="doctor",
        cascade="all, delete-orphan",
        lazy="select",
    )

    def __repr__(self) -> str:
        return f"<Doctor id={self.id} full_name={self.full_name!r}>"
