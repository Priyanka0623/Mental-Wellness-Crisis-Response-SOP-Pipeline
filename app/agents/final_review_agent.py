from datetime import datetime, timezone
from app.models.schemas import Scenario, AgentResult, PipelineReport


class FinalReviewAgent:
    name = "Final Review and Export Agent"

    def run(self, scenario: Scenario, report: dict) -> AgentResult:
        created_at = report.get("created_at")
        if hasattr(created_at, "isoformat"):
            report["created_at"] = created_at.isoformat()
        report["human_review_visible"] = True
        return AgentResult(agent=self.name, status="complete", output={"finalized": True, "human_review_visible": True})
