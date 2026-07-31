"""Emergency event model for urgent incidents."""

from datetime import datetime, timezone

from app.extensions import db
from models.enums import EmergencyStatusEnum, SeverityEnum


class EmergencyEvent(db.Model):
    """Tracks emergency events reported by or for a user."""

    __tablename__ = "emergency_events"
    __table_args__ = (
        db.Index("ix_emergency_events_user_created", "user_id", "created_at"),
        db.Index("ix_emergency_events_status", "emergency_status"),
    )

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    emergency_type = db.Column(db.String(150), nullable=False, index=True)
    severity = db.Column(
        db.Enum(SeverityEnum, native_enum=False),
        nullable=False,
        default=SeverityEnum.HIGH,
    )
    nearest_hospital = db.Column(db.String(250), nullable=True)
    ambulance_requested = db.Column(db.Boolean, nullable=False, default=False)
    emergency_status = db.Column(
        db.Enum(EmergencyStatusEnum, native_enum=False),
        nullable=False,
        default=EmergencyStatusEnum.OPEN,
    )
    location = db.Column(db.String(500), nullable=True)
    created_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
        index=True,
    )

    user = db.relationship("User", back_populates="emergency_events")

    def __repr__(self) -> str:
        return f"<EmergencyEvent id={self.id} emergency_type={self.emergency_type!r}>"
