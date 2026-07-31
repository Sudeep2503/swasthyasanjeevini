"""Health timeline model for chronologically organizing events."""

from app.extensions import db


class HealthTimeline(db.Model):
    """Represents a timeline event for a user's health journey."""

    __tablename__ = "health_timelines"
    __table_args__ = (db.Index("ix_health_timeline_user_date", "user_id", "event_date"),)

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    event_type = db.Column(db.String(100), nullable=False, index=True)
    event_title = db.Column(db.String(250), nullable=False)
    event_description = db.Column(db.Text, nullable=True)
    event_date = db.Column(db.Date, nullable=False, index=True)

    user = db.relationship("User", back_populates="timeline_events")

    def __repr__(self) -> str:
        return f"<HealthTimeline id={self.id} event_title={self.event_title!r}>"
