"""Medication model for ongoing medication management."""

from datetime import date

from app.extensions import db


class Medication(db.Model):
    """Tracks medicine usage for a patient."""

    __tablename__ = "medications"
    __table_args__ = (db.Index("ix_medications_user_name", "user_id", "medicine_name"),)

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    medicine_name = db.Column(db.String(250), nullable=False, index=True)
    dosage = db.Column(db.String(100), nullable=True)
    frequency = db.Column(db.String(100), nullable=True)
    start_date = db.Column(db.Date, nullable=True, default=date.today)
    end_date = db.Column(db.Date, nullable=True)
    currently_taking = db.Column(db.Boolean, nullable=False, default=True, index=True)

    user = db.relationship("User", back_populates="medications")

    def __repr__(self) -> str:
        return f"<Medication id={self.id} medicine_name={self.medicine_name!r}>"
