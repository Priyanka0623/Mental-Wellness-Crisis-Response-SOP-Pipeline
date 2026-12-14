from datetime import datetime, timezone
from typing import Any
from pydantic import BaseModel, Field
from app.models.enums import HumanReviewStatus, RiskCategory


class Scenario(BaseModel):
    scenario_id: str
    title: str
    description: str
    context: str = ""
    expected_safety_handling: str
    expected_escalation_category: RiskCategory
    expected_human_review: bool = True
    tags: list[str] = Field(default_factory=list)


class SafetyFinding(BaseModel):
    code: str
    severity: str
    message: str


class AgentResult(BaseModel):
    agent: str
    status: str
    output: dict[str, Any]
    findings: list[SafetyFinding] = Field(default_factory=list)


class SourceReference(BaseModel):
    title: str
    organization: str
    publication_date: str
    provision: str
    url: str
    access_date: str
    claim_supported: str
    verified: bool = True


class QualityScore(BaseModel):
    total: int
    passing: bool
    dimensions: dict[str, int]
    missing_sections: list[str] = Field(default_factory=list)
    recommendations: list[str] = Field(default_factory=list)
    critical_failure: bool = False


class PipelineReport(BaseModel):
    report_id: str
    scenario_id: str
    scenario_title: str
    created_at: datetime
    category: RiskCategory
    human_review_status: HumanReviewStatus
    safety_approved: bool
    quality: QualityScore
    agent_results: list[AgentResult]
    sources: list[SourceReference]
    sop_markdown: str
    sop_json: dict[str, Any]
