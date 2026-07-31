"""AI symptom analysis model for clinical assessments."""

from datetime import datetime, timezone

from app.extensions import db
from models.enums import RiskLevelEnum


class AISymptomAnalysis(db.Model):
    """Stores AI-generated symptom analysis and recommendations."""

    __tablename__ = "ai_symptom_analyses"
    __table_args__ = (
        db.Index("ix_ai_analyses_user_created", "user_id", "created_at"),
        db.Index("ix_ai_analyses_risk", "risk_level"),
    )

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    symptoms = db.Column(db.Text, nullable=False)
    predicted_condition = db.Column(db.String(250), nullable=True)
    confidence_score = db.Column(db.Float, nullable=True)
    risk_level = db.Column(
        db.Enum(RiskLevelEnum, native_enum=False),
        nullable=True,
        default=RiskLevelEnum.LOW,
    )
    ai_explanation = db.Column(db.Text, nullable=True)
    suggested_specialization = db.Column(db.String(150), nullable=True)
    recommended_tests = db.Column(db.Text, nullable=True)
    emergency_detected = db.Column(db.Boolean, nullable=False, default=False)
    created_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
        index=True,
    )

    user = db.relationship("User", back_populates="ai_analyses")

    def __repr__(self) -> str:
        return f"<AISymptomAnalysis id={self.id} predicted_condition={self.predicted_condition!r}>"
