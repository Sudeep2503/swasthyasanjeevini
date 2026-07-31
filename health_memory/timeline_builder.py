"""Build compact timeline events from existing health records."""

from datetime import date

from app.extensions import db
from models.health_timeline import HealthTimeline
from health_memory.event_classifier import EventClassifier


class TimelineBuilder:
    """Create and persist timeline entries from existing patient records."""

    @staticmethod
    def build_from_records(user_id: int, records: list[tuple[str, object]]) -> list[HealthTimeline]:
        """Create timeline rows from the provided records list."""
        created_events: list[HealthTimeline] = []
        for record_type, record in records:
            event_type, title, description = EventClassifier.classify(record, record_type)
            event_date = TimelineBuilder._extract_date(record)
            if not event_date:
                continue
            timeline_event = HealthTimeline(
                user_id=user_id,
                event_type=event_type,
                event_title=title,
                event_description=description,
                event_date=event_date,
            )
            db.session.add(timeline_event)
            created_events.append(timeline_event)
        db.session.commit()
        return created_events

    @staticmethod
    def _extract_date(record: object):
        """Extract a usable date from a record in a best-effort manner."""
        for attr in ["diagnosis_date", "start_date", "date_taken", "uploaded_date", "appointment_date", "created_at"]:
            value = getattr(record, attr, None)
            if isinstance(value, date):
                return value
            if hasattr(value, "date"):
                return value.date()
        return None
