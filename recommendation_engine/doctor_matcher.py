"""Match doctors against an AI-selected specialization and patient context."""

from typing import Any

from models.doctor import Doctor


class DoctorMatcher:
    """Fetch and filter doctors that are relevant to the requested specialization."""

    @staticmethod
    def find_candidates(specialization: str | None, city: str | None, limit: int = 10) -> list[Doctor]:
        """Retrieve doctors matching the specialization and optionally the city."""
        query = Doctor.query
        if specialization:
            query = query.filter(Doctor.specialization.ilike(f"%{specialization}%"))
        if city:
            query = query.filter(Doctor.city.ilike(f"%{city}%"))
        return query.order_by(Doctor.rating.desc(), Doctor.years_of_experience.desc()).limit(limit).all()
