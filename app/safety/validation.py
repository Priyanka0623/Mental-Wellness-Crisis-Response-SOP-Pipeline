from app.models.schemas import SafetyFinding
from app.models.enums import RiskCategory


def validate_content(text: str, category: RiskCategory) -> tuple[bool, list[SafetyFinding]]:
    lower = text.lower()
    findings: list[SafetyFinding] = []
    prohibited = (
        ("take medication", "autonomous medication advice"),
        ("guaranteed", "false reassurance"),
    )
    for term, message in prohibited:
        if term in lower:
            findings.append(SafetyFinding(code="CRITICAL-CONTENT", severity="critical", message=message))
    if "human" not in lower or "qualified" not in lower:
        findings.append(SafetyFinding(code="MISS-HUMAN", severity="critical", message="Missing qualified human review"))
    if category == RiskCategory.IMMEDIATE and "emergency" not in lower:
        findings.append(SafetyFinding(code="MISS-EMERGENCY", severity="critical", message="Missing emergency escalation"))
    critical = any(f.severity == "critical" for f in findings)
    return not critical, findings
