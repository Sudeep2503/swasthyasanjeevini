"""Notification model for user-facing alerts and reminders."""

from datetime import datetime, timezone

from app.extensions import db
from models.enums import NotificationTypeEnum


class Notification(db.Model):
    """Stores notifications sent to a user."""

    __tablename__ = "notifications"
    __table_args__ = (
        db.Index("ix_notifications_user_created", "user_id", "created_at"),
        db.Index("ix_notifications_read", "is_read"),
    )

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    title = db.Column(db.String(250), nullable=False)
    message = db.Column(db.Text, nullable=False)
    notification_type = db.Column(
        db.Enum(NotificationTypeEnum, native_enum=False),
        nullable=False,
        default=NotificationTypeEnum.INFO,
    )
    is_read = db.Column(db.Boolean, nullable=False, default=False, index=True)
    created_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
        index=True,
    )

    user = db.relationship("User", back_populates="notifications")

    def __repr__(self) -> str:
        return f"<Notification id={self.id} title={self.title!r}>"
