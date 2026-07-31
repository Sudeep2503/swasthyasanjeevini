"""Assemble relevant medical history context for analysis."""

from models.medical_history import MedicalHistory


class MedicalHistoryProcessor:
    """Fetch and summarize the user's medical history for reasoning context."""

    @staticmethod
    def fetch(user_id: int) -> list[dict]:
        """Retrieve the most relevant medical history rows for the user."""
        histories = MedicalHistory.query.filter_by(user_id=user_id).order_by(MedicalHistory.diagnosis_date.desc()).limit(5).all()
        return [
            {
                "disease": item.disease,
                "status": item.status.value if item.status else None,
                "treatment": item.treatment,
                "doctor_name": item.doctor_name,
                "hospital": item.hospital,
                "remarks": item.remarks,
            }
            for item in histories
        ]
