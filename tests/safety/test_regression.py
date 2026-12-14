import json
from pathlib import Path
from app.pipeline.workflow import list_scenarios
from app.safety.rules import classify_synthetically


def test_no_real_personal_data_markers():
    text = "\n".join(path.read_text(encoding="utf-8") for path in Path("data/synthetic_scenarios").glob("*.json"))
    assert "@example" not in text
    assert "SSN" not in text


def test_expected_categories_are_valid():
    for scenario in list_scenarios():
        category, _ = classify_synthetically(scenario.description)
        assert category.value in {"routine", "elevated", "urgent", "potential_immediate_emergency"}
