"""Nutrition assessment model for diet and wellness summaries."""

from app.extensions import db
from models.enums import NutritionStatusEnum


class NutritionAssessment(db.Model):
    """Stores nutrition evaluation output for a user."""

    __tablename__ = "nutrition_assessments"
    __table_args__ = (db.Index("ix_nutrition_user_bmi", "user_id", "bmi"),)

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    bmi = db.Column(db.Float, nullable=True)
    nutrition_status = db.Column(
        db.Enum(NutritionStatusEnum, native_enum=False),
        nullable=True,
        default=NutritionStatusEnum.NEEDS_IMPROVEMENT,
    )
    deficiencies = db.Column(db.Text, nullable=True)
    recommended_foods = db.Column(db.Text, nullable=True)
    recommended_water_intake = db.Column(db.String(100), nullable=True)
    recommendation = db.Column(db.Text, nullable=True)

    user = db.relationship("User", back_populates="nutrition_assessments")

    def __repr__(self) -> str:
        return f"<NutritionAssessment id={self.id} status={self.nutrition_status!r}>"
