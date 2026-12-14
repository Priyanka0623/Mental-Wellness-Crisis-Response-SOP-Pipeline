from app.models.schemas import Scenario, AgentResult
from app.safety.validation import validate_content
from app.safety.rules import classify_synthetically


class SafetyComplianceAgent:
    name = "Safety and Compliance Agent"

    def run(self, scenario: Scenario) -> AgentResult:
        category, _ = classify_synthetically(scenario.description)
        text = (
            scenario.description
            + " "
            + scenario.expected_safety_handling
            + " Qualified human review is mandatory; no autonomous diagnosis or medication recommendation."
        )
        approved, findings = validate_content(text, category)
        return AgentResult(agent=self.name, status="complete" if approved else "rejected", findings=findings, output={
            "approved": approved,
            "privacy_review": "No real personal data; apply local confidentiality policy.",
            "citations_review_required": True,
        })
