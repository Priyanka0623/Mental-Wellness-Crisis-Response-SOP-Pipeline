from app.models.enums import RiskCategory


ESCALATION_MATRIX = {
    RiskCategory.ROUTINE: "Support, check-in, and optional routine professional resources.",
    RiskCategory.ELEVATED: "Prompt qualified professional review and reassessment.",
    RiskCategory.URGENT: "Prompt qualified human intervention; do not leave the person alone if policy and safety allow.",
    RiskCategory.IMMEDIATE: "Immediately activate locally verified emergency procedures and qualified human intervention.",
}
