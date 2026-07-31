"""Doctor brief model for generated patient summaries."""

from datetime import datetime, timezone

from app.extensions import db


class DoctorBrief(db.Model):
    """Stores generated doctor briefs and related artifacts."""

    __tablename__ = "doctor_briefs"
    __table_args__ = (db.Index("ix_doctor_briefs_user_generated", "user_id", "generated_at"),)

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    appointment_id = db.Column(
        db.Integer,
        db.ForeignKey("appointments.id", ondelete="CASCADE"),
        nullable=False,
        unique=True,
        index=True,
    )
    summary = db.Column(db.Text, nullable=False)
    suggested_tests = db.Column(db.Text, nullable=True)
    medicines = db.Column(db.Text, nullable=True)
    nutrition_notes = db.Column(db.Text, nullable=True)
    doctor_notes = db.Column(db.Text, nullable=True)
    pdf_path = db.Column(db.String(500), nullable=True)
    qr_code_path = db.Column(db.String(500), nullable=True)
    generated_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
        index=True,
    )

    user = db.relationship("User", back_populates="doctor_briefs")
    appointment = db.relationship("Appointment", back_populates="doctor_brief")

    def __repr__(self) -> str:
        return f"<DoctorBrief id={self.id} appointment_id={self.appointment_id}>"
