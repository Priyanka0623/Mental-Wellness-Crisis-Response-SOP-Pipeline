from datetime import date
from app.models.schemas import Scenario, AgentResult
from app.safety.escalation import ESCALATION_MATRIX
from app.safety.rules import classify_synthetically


class SOPGenerationAgent:
    name = "SOP Generation Agent"

    def run(self, scenario: Scenario) -> AgentResult:
        category, _ = classify_synthetically(scenario.description)
        sop = {
            "sop_id": f"SOP-{scenario.scenario_id}",
            "title": f"Crisis Response SOP: {scenario.title}",
            "version": "1.0",
            "creation_date": date(2026, 12, 14).isoformat(),
            "applicable_scenario": scenario.scenario_id,
            "purpose": "Provide a safe, documented, human-supervised intake and escalation process for a synthetic scenario.",
            "scope": "Synthetic training and operational review; not a clinical tool or substitute for licensed professionals.",
            "definitions": ["Routine: wellness or stress concern.", "Elevated: professional review indicated.", "Urgent: prompt qualified intervention indicated.", "Immediate: emergency escalation indicated."],
            "roles": ["Intake operator", "Supervisor or designated professional", "Emergency coordinator", "Documentation owner"],
            "trigger_conditions": [category.value, "Change in observable risk", "Unclear or incomplete information"],
            "risk_classification": category.value,
            "steps": [
                "Pause and move to a safe, private setting appropriate to the environment.",
                "Use supportive, nonjudgmental communication; do not diagnose or provide medication advice.",
                "Confirm immediate danger only by asking directly within approved local training.",
                "Activate the locally verified emergency or crisis pathway for the applicable jurisdiction.",
                "Notify a qualified human professional and document the handover.",
                "Arrange follow-up and record unresolved concerns.",
            ],
            "escalation_matrix": {key.value: value for key, value in ESCALATION_MATRIX.items()},
            "communication_guidance": "Use plain language, validate concern, avoid promises or false reassurance, explain next steps.",
            "documentation_requirements": "Record source information, actions taken, category, contacts, approvals, and privacy handling.",
            "follow_up": "Schedule reassessment according to local policy and assigned human professional.",
            "safety_warnings": ["No autonomous diagnosis", "No medication recommendations", "No replacement of licensed professionals", "Human approval required"],
            "human_approval_status": "required",
            "supporting_references": ["WHO 2014: Preventing suicide: A global imperative", "SAMHSA 988 Lifeline", "NIMH 5 Action Steps"],
        }
        return AgentResult(agent=self.name, status="complete", output={"sop": sop})
