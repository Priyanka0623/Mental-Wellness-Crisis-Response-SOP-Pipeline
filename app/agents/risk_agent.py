from app.models.schemas import Scenario, AgentResult
from app.safety.rules import classify_synthetically
from app.safety.escalation import ESCALATION_MATRIX


class RiskAssessmentAgent:
    name = "Risk Assessment Agent"

    def run(self, scenario: Scenario) -> AgentResult:
        category, flags = classify_synthetically(scenario.description)
        uncertainty = "Ambiguous details require qualified human review." if len(scenario.context) < 20 else "Classification is precautionary, not clinical."
        return AgentResult(agent=self.name, status="complete", output={
            "risk_category": category.value,
            "warning_indicators": flags,
            "explanation": ESCALATION_MATRIX[category],
            "uncertainty": uncertainty,
            "clinical_diagnosis": False,
        })
