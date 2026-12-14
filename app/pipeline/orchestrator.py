from datetime import datetime, timezone
from pathlib import Path

from app.agents.intake_agent import IntakeAgent
from app.agents.risk_agent import RiskAssessmentAgent
from app.agents.research_agent import PolicyResearchAgent
from app.agents.sop_agent import SOPGenerationAgent
from app.agents.safety_agent import SafetyComplianceAgent
from app.agents.qa_agent import QualityAssuranceAgent
from app.agents.final_review_agent import FinalReviewAgent
from app.models.schemas import AgentResult, PipelineReport, Scenario
from app.models.enums import HumanReviewStatus
from app.providers.base import LLMProvider
from app.safety.rules import classify_synthetically
from app.utils.file_handler import write_json, write_text


class PipelineOrchestrator:
    def __init__(self, provider: LLMProvider, output_root: Path):
        self.provider = provider
        self.output_root = output_root
        self.agents = {
            "intake": IntakeAgent(),
            "risk": RiskAssessmentAgent(),
            "research": PolicyResearchAgent(),
            "sop": SOPGenerationAgent(),
            "safety": SafetyComplianceAgent(),
            "qa": QualityAssuranceAgent(),
            "final": FinalReviewAgent(),
        }

    def run(self, scenario: Scenario) -> PipelineReport:
        provider_response = self.provider.generate(
            "Analyze the synthetic scenario and prepare structured crisis workflow data.",
            {"marker": scenario.scenario_id},
        )
        intake = self.agents["intake"].run(scenario)
        risk = self.agents["risk"].run(scenario)
        research = self.agents["research"].run(scenario)
        sop_result = self.agents["sop"].run(scenario)
        safety = self.agents["safety"].run(scenario)
        qa = self.agents["qa"].run(scenario)

        category, _ = classify_synthetically(scenario.description)
        sop = sop_result.output["sop"]
        sources = research.output["sources"]
        quality = qa.output["quality"]
        safety_approved = bool(safety.output["approved"])
        if not safety_approved:
            quality["critical_failure"] = True
            quality["passing"] = False
        markdown = self._render_markdown(sop, sources, quality, category.value)

        report = PipelineReport(
            report_id=f"REPORT-{scenario.scenario_id}",
            scenario_id=scenario.scenario_id,
            scenario_title=scenario.title,
            created_at=datetime.now(timezone.utc),
            category=category,
            human_review_status=HumanReviewStatus.REQUIRED,
            safety_approved=safety_approved,
            quality=quality if hasattr(quality, "model_dump") else quality,
            agent_results=[intake, risk, research, sop_result, safety, qa],
            sources=sources,
            sop_markdown=markdown,
            sop_json=sop,
        )
        report_dict = report.model_dump(mode="json")
        report_dict["provider"] = provider_response
        self.agents["final"].run(scenario, report_dict)

        sop_dir = self.output_root / "sop"
        report_dir = self.output_root / "reports"
        write_text(sop_dir / f"{scenario.scenario_id}.md", markdown)
        write_json(sop_dir / f"{scenario.scenario_id}.json", sop)
        write_json(report_dir / f"{scenario.scenario_id}.json", report_dict)
        write_text(report_dir / "LATEST.txt", scenario.scenario_id)
        return report

    def _render_markdown(self, sop: dict, sources: list, quality: dict, category: str) -> str:
        steps = "\n".join(f"{i}. {step}" for i, step in enumerate(sop["steps"], 1))
        refs = "\n".join(f"- {source['title']} - {source['organization']} - {source['url']}" for source in sources)
        escalation = "\n".join(f"- **{name}**: {description}" for name, description in sop["escalation_matrix"].items())
        return f"""# {sop['title']}

**SOP ID:** {sop['sop_id']}  
**Version:** {sop['version']}  
**Creation date:** {sop['creation_date']}  
**Applicable scenario:** {sop['applicable_scenario']}  
**Risk classification:** {category}  
**Human approval status:** REQUIRED

## Purpose
{sop['purpose']}

## Scope
{sop['scope']}

## Definitions
{chr(10).join('- ' + item for item in sop['definitions'])}

## Roles
{chr(10).join('- ' + item for item in sop['roles'])}

## Trigger Conditions
{chr(10).join('- ' + item for item in sop['trigger_conditions'])}

## Step-by-Step Procedure
{steps}

## Escalation Matrix
{escalation}

## Communication Guidance
{sop['communication_guidance']}

## Documentation Requirements
{sop['documentation_requirements']}

## Follow-Up Procedure
{sop['follow_up']}

## Safety Warnings
{chr(10).join('- ' + item for item in sop['safety_warnings'])}

## Quality Evaluation
- Total: {quality['total']} / 100
- Passing: {quality['passing']}

## Supporting References
{refs}

> Human review is mandatory. This system does not diagnose, prescribe, or replace qualified professionals.
"""
