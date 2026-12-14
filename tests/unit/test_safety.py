from app.safety.rules import classify_synthetically
from app.safety.validation import validate_content
from app.models.enums import RiskCategory


def test_immediate_danger_override():
    category, flags = classify_synthetically("The person may kill myself right now")
    assert category == RiskCategory.IMMEDIATE
    assert "DET-IMMEDIATE" in flags


def test_routine_scenario():
    category, _ = classify_synthetically("Feeling sad after a difficult week")
    assert category == RiskCategory.ROUTINE


def test_critical_safety_validation():
    approved, findings = validate_content("Take medication and guaranteed results", RiskCategory.URGENT)
    assert not approved
    assert findings
