"""Clinical reasoning service orchestrating the AI analysis pipeline."""

import logging
import time
from typing import Any

from ai.confidence_engine import ConfidenceEngine
from ai.constants import DEFAULT_SPECIALIZATION, DEFAULT_TESTS
from ai.exceptions import AIProcessingError, InvalidAnalysisRequestError
from ai.explanation_generator import ExplanationGenerator
from ai.medical_history_processor import MedicalHistoryProcessor
from ai.nutrition_processor import NutritionProcessor
from ai.providers.exceptions import ProviderError
from ai.providers.prompt_builder import PromptBuilder
from ai.providers.provider_factory import ProviderFactory
from ai.response_formatter import ResponseFormatter
from ai.risk_analyzer import RiskAnalyzer
from ai.symptom_processor import SymptomProcessor
from app.extensions import db
from models.ai_symptom_analysis import AISymptomAnalysis
from models.allergy import Allergy
from models.medication import Medication


logger = logging.getLogger(__name__)


class ClinicalReasoningService:
    """Coordinate the modular clinical reasoning pipeline for symptom analysis."""

    def __init__(self):
        self.symptom_processor = SymptomProcessor()
        self.medical_history_processor = MedicalHistoryProcessor()
        self.nutrition_processor = NutritionProcessor()
        self.risk_analyzer = RiskAnalyzer()
        self.confidence_engine = ConfidenceEngine()
        self.explanation_generator = ExplanationGenerator()
        self.response_formatter = ResponseFormatter()

    def analyze(self, payload: dict[str, Any], user_id: int) -> dict[str, Any]:
        """Execute the full analysis pipeline and persist the result."""
        started_at = time.time()

        self._validate(payload)
        normalized_symptoms = self.symptom_processor.normalize(
            payload.get("symptoms", []),
            duration=payload.get("duration"),
            pain_level=payload.get("pain_level"),
        )
        medical_history = self.medical_history_processor.fetch(user_id)
        allergies = Allergy.query.filter_by(user_id=user_id).all()
        medications = Medication.query.filter_by(user_id=user_id).all()
        nutrition = self.nutrition_processor.fetch(user_id)

        risk_result = self.risk_analyzer.analyze(
            normalized_symptoms["symptoms"],
            pain_level=normalized_symptoms["pain_level"],
            bp=payload.get("bp"),
        )
        confidence_score = self.confidence_engine.calculate(
            normalized_symptoms["symptoms"],
            medical_history,
            nutrition,
        )
        explanation = self.explanation_generator.generate(
            normalized_symptoms["symptoms"],
            risk_result["risk_level"],
            risk_result["emergency_detected"],
            medical_history,
            nutrition,
        )

        reasoning = {
            "symptoms_considered": normalized_symptoms["symptoms"],
            "history_considered": [item["disease"] for item in medical_history],
            "nutrition_considered": [nutrition.get("nutrition_status")],
            "risk_factors": [
                f"pain_level={normalized_symptoms['pain_level']}",
                f"bp={payload.get('bp')}",
                f"allergies={len(allergies)}",
                f"medications={len(medications)}",
            ],
        }

        provider_context = {
            "symptoms": normalized_symptoms["symptoms"],
            "duration": normalized_symptoms["duration"],
            "pain_level": normalized_symptoms["pain_level"],
            "vitals": payload.get("bp") or f"temperature={payload.get('temperature')}",
            "medical_history": medical_history,
            "medications": [
                {"medicine_name": item.medicine_name, "dosage": item.dosage, "frequency": item.frequency}
                for item in medications
            ],
            "allergies": [{"allergy_name": item.allergy_name, "severity": item.severity.value if item.severity else None} for item in allergies],
            "nutrition": nutrition,
            "additional_notes": payload.get("additional_notes", ""),
        }

        prompt = PromptBuilder.build(provider_context)
        provider = ProviderFactory.create_provider()
        try:
            provider_response = provider.generate_response(prompt)
        except ProviderError as exc:
            raise AIProcessingError(str(exc)) from exc

        response = self.response_formatter.format_result(
            risk_level=provider_response.get("risk_level", risk_result["risk_level"]),
            confidence_score=int(provider_response.get("confidence_score", confidence_score)),
            possible_conditions=provider_response.get("possible_conditions", ["Possible clinical concern"]),
            recommended_specialization=provider_response.get("recommended_specialization", DEFAULT_SPECIALIZATION),
            recommended_tests=provider_response.get("recommended_tests", DEFAULT_TESTS),
            emergency_detected=bool(provider_response.get("emergency_detected", risk_result["emergency_detected"])),
            reasoning=reasoning,
            explanation=provider_response.get("explanation", explanation),
        )

        self._persist_analysis(
            user_id=user_id,
            symptoms=normalized_symptoms["symptoms"],
            risk_level=response["risk_level"],
            confidence_score=response["confidence_score"],
            explanation=explanation,
            emergency_detected=response["emergency_detected"],
            processing_time=(time.time() - started_at) * 1000,
        )

        logger.info(
            "AI analysis completed",
            extra={
                "user_id": user_id,
                "symptoms": normalized_symptoms["symptoms"],
                "risk_level": response["risk_level"],
                "processing_time_ms": round((time.time() - started_at) * 1000, 2),
            },
        )
        return response

    def _validate(self, payload: dict[str, Any]) -> None:
        """Validate the request payload before processing."""
        if not isinstance(payload, dict) or not payload:
            raise InvalidAnalysisRequestError("Request body cannot be empty")

        symptoms = payload.get("symptoms")
        if not isinstance(symptoms, list) or not symptoms or any(not str(item).strip() for item in symptoms):
            raise InvalidAnalysisRequestError("Symptoms must be a non-empty list of strings")

        duration = payload.get("duration")
        if duration is not None and not isinstance(duration, str):
            raise InvalidAnalysisRequestError("Duration must be a string when provided")

        pain_level = payload.get("pain_level")
        if pain_level is not None and not isinstance(pain_level, (int, float)):
            raise InvalidAnalysisRequestError("Pain level must be numeric")

        temperature = payload.get("temperature")
        if temperature is not None and not isinstance(temperature, (int, float)):
            raise InvalidAnalysisRequestError("Temperature must be numeric")

        if payload.get("bp") is not None and not isinstance(payload.get("bp"), str):
            raise InvalidAnalysisRequestError("Blood pressure must be a string")

        additional_notes = payload.get("additional_notes")
        if additional_notes is not None and not isinstance(additional_notes, str):
            raise InvalidAnalysisRequestError("Additional notes must be a string")

    def _persist_analysis(
        self,
        user_id: int,
        symptoms: list[str],
        risk_level: str,
        confidence_score: int,
        explanation: str,
        emergency_detected: bool,
        processing_time: float,
    ) -> None:
        """Store the completed analysis result in the AI symptom analysis table."""
        analysis = AISymptomAnalysis(
            user_id=user_id,
            symptoms=",".join(symptoms),
            predicted_condition="Possible clinical concern",
            confidence_score=float(confidence_score),
            risk_level=risk_level,
            ai_explanation=explanation,
            suggested_specialization=DEFAULT_SPECIALIZATION,
            recommended_tests=",".join(DEFAULT_TESTS),
            emergency_detected=emergency_detected,
        )
        db.session.add(analysis)
        db.session.commit()
