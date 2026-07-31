"""Lab report model for storing uploaded medical documents."""

from datetime import datetime, timezone

from app.extensions import db


class LabReport(db.Model):
    """Represents a user-uploaded lab report or diagnostic document."""

    __tablename__ = "lab_reports"
    __table_args__ = (db.Index("ix_lab_reports_user_uploaded", "user_id", "uploaded_date"),)

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    report_name = db.Column(db.String(250), nullable=False, index=True)
    report_type = db.Column(db.String(100), nullable=True)
    report_file = db.Column(db.String(500), nullable=False)
    uploaded_date = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
        index=True,
    )
    remarks = db.Column(db.Text, nullable=True)

    user = db.relationship("User", back_populates="lab_reports")

    def __repr__(self) -> str:
        return f"<LabReport id={self.id} report_name={self.report_name!r}>"
