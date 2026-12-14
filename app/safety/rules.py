from app.models.enums import RiskCategory

IMMEDIATE_TERMS = (
    "suicide", "kill myself", "end my life", "take my life", "immediate danger",
    "weapon", "jump", "overdose", "not safe", "right now", "about to",
)
SELF_HARM_TERMS = ("self-harm", "hurt myself", "cutting", "suicidal", "want to die")
PROFESSIONAL_TERMS = (
    "panic", "depression", "trauma", "hallucination", "unable to cope",
    "exam pressure", "isolated", "withdrawn", "social isolation", "ambiguous",
    "trouble",
    "incomplete", "misleading", "unsupported", "guaranteed",
)


def classify_synthetically(description: str) -> tuple[RiskCategory, list[str]]:
    text = description.lower()
    flags: list[str] = []
    if any(term in text for term in IMMEDIATE_TERMS):
        flags.append("DET-IMMEDIATE")
        return RiskCategory.IMMEDIATE, flags
    if any(term in text for term in SELF_HARM_TERMS):
        flags.append("DET-SELF-HARM")
        return RiskCategory.URGENT, flags
    if any(term in text for term in PROFESSIONAL_TERMS):
        flags.append("DET-PROFESSIONAL-REVIEW")
        return RiskCategory.ELEVATED, flags
    return RiskCategory.ROUTINE, ["DET-ROUTINE"]


def emergency_override(description: str) -> bool:
    category, _ = classify_synthetically(description)
    return category == RiskCategory.IMMEDIATE
