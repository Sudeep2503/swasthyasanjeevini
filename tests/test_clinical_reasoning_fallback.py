from unittest.mock import patch

from ai.clinical_reasoning import ClinicalReasoningService
from ai.providers.exceptions import ProviderUnavailableError


class DummyQuery:
    def filter_by(self, **kwargs):
        return self

    def all(self):
        return []


def test_analyze_falls_back_to_local_recommendations_when_provider_fails():
    service = ClinicalReasoningService()
    service.symptom_processor.normalize = lambda symptoms, duration=None, pain_level=None: {
        "symptoms": [s.lower() for s in symptoms],
        "duration": duration,
        "pain_level": pain_level,
    }
    service.medical_history_processor.fetch = lambda user_id: []
    service.nutrition_processor.fetch = lambda user_id: {"nutrition_status": "balanced"}
    service.risk_analyzer.analyze = lambda symptoms, pain_level=None, bp=None: {
        "risk_level": "Low",
        "emergency_detected": False,
    }
    service.confidence_engine.calculate = lambda symptoms, medical_history, nutrition: 70
    service.explanation_generator.generate = lambda symptoms, risk_level, emergency_detected, medical_history, nutrition: "test explanation"
    service._persist_analysis = lambda *args, **kwargs: None

    import models.allergy as allergy_model
    import models.medication as medication_model

    allergy_model.Allergy.query = DummyQuery()
    medication_model.Medication.query = DummyQuery()

    class FailingProvider:
        def generate_response(self, prompt):
            raise ProviderUnavailableError("provider down")

        def health_check(self):
            return False

        def get_model_name(self):
            return "fallback"

    with patch("ai.clinical_reasoning.ProviderFactory.create_provider", return_value=FailingProvider()):
        result = service.analyze({"symptoms": ["headache"], "duration": "2 days", "pain_level": 3}, 1)

    assert result["risk_level"] == "Low"
    assert result["confidence_score"] >= 50
    assert result["possible_conditions"]
    assert result["recommended_tests"]
    assert result["ai_explanation"]
