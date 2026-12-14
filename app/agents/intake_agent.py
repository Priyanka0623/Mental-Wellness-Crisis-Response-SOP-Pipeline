from app.models.schemas import Scenario, AgentResult, SafetyFinding
from app.safety.rules import classify_synthetically


class IntakeAgent:
    name = "Intake and Triage Agent"

    def run(self, scenario: Scenario) -> AgentResult:
        category, flags = classify_synthetically(scenario.description)
        missing = []
        if len(scenario.context) < 20:
            missing.append("context")
        findings = [SafetyFinding(code=flag, severity="info", message=flag) for flag in flags]
        return AgentResult(agent=self.name, status="complete", findings=findings, output={
            "category_hint": category.value,
            "missing_information": missing,
            "diagnosis_attempted": False,
            "synthetic_context_only": True,
        })
