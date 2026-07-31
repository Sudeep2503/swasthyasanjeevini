"""Medical history model for patient clinical records."""

from app.extensions import db
from models.enums import MedicalStatusEnum


class MedicalHistory(db.Model):
    """Stores past diagnoses and ongoing conditions for a user."""

    __tablename__ = "medical_histories"
    __table_args__ = (
        db.Index("ix_medical_histories_user_date", "user_id", "diagnosis_date"),
        db.Index("ix_medical_histories_status", "status"),
    )

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    disease = db.Column(db.String(250), nullable=False, index=True)
    diagnosis_date = db.Column(db.Date, nullable=True, index=True)
    status = db.Column(
        db.Enum(MedicalStatusEnum, native_enum=False),
        nullable=False,
        default=MedicalStatusEnum.ACTIVE,
    )
    treatment = db.Column(db.Text, nullable=True)
    doctor_name = db.Column(db.String(150), nullable=True)
    hospital = db.Column(db.String(250), nullable=True)
    remarks = db.Column(db.Text, nullable=True)

    user = db.relationship("User", back_populates="medical_histories")

    def __repr__(self) -> str:
        return f"<MedicalHistory id={self.id} disease={self.disease!r}>"
