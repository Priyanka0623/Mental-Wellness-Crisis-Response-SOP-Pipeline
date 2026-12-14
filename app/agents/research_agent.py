from datetime import date
from app.models.schemas import Scenario, AgentResult, SourceReference


class PolicyResearchAgent:
    name = "Policy and Research Agent"

    def run(self, scenario: Scenario) -> AgentResult:
        access_date = date(2026, 12, 14).isoformat()
        sources = [
            SourceReference(
                title="Preventing suicide: A global imperative",
                organization="World Health Organization",
                publication_date="2014",
                provision="Section on supportive contact and access to emergency or professional care",
                url="https://www.who.int/publications/i/item/9789241564779",
                access_date=access_date,
                claim_supported="Use supportive communication and prompt escalation to qualified care.",
            ),
            SourceReference(
                title="988 Suicide & Crisis Lifeline",
                organization="U.S. Substance Abuse and Mental Health Services Administration",
                publication_date="Operational information: accessed 2026",
                provision="Official emergency/crisis contact information",
                url="https://988lifeline.org/",
                access_date=access_date,
                claim_supported="Example US crisis pathway; must be replaced with jurisdiction-specific verification.",
                verified=True,
            ),
            SourceReference(
                title="National Institute of Mental Health: 5 Action Steps",
                organization="U.S. National Institute of Mental Health",
                publication_date="Updated 2024",
                provision="Ask, keep safe, stay with, help remove lethal means, call emergency or crisis services",
                url="https://www.nimh.nih.gov/health/publications/5-action-steps",
                access_date=access_date,
                claim_supported="General immediate-safety steps, subject to local policy.",
            ),
        ]
        return AgentResult(agent=self.name, status="complete", output={"sources": [s.model_dump() for s in sources]})
