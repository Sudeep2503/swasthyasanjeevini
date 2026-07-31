"""Vaccination model for immunization records."""

from app.extensions import db


class Vaccination(db.Model):
    """Stores vaccination details for a user."""

    __tablename__ = "vaccinations"
    __table_args__ = (db.Index("ix_vaccinations_user_date", "user_id", "date_taken"),)

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    vaccine_name = db.Column(db.String(250), nullable=False, index=True)
    date_taken = db.Column(db.Date, nullable=False, index=True)
    next_due_date = db.Column(db.Date, nullable=True)

    user = db.relationship("User", back_populates="vaccinations")

    def __repr__(self) -> str:
        return f"<Vaccination id={self.id} vaccine_name={self.vaccine_name!r}>"
