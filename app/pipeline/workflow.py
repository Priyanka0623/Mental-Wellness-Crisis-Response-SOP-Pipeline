from pathlib import Path
from app.config import ROOT
from app.models.schemas import Scenario
from app.utils.file_handler import read_json


def list_scenarios() -> list[Scenario]:
    directory = ROOT / "data" / "synthetic_scenarios"
    scenarios = []
    for path in sorted(directory.glob("*.json")):
        scenarios.append(Scenario.model_validate(read_json(path)))
    return scenarios


def get_scenario(scenario_id: str) -> Scenario:
    for scenario in list_scenarios():
        if scenario.scenario_id.upper() == scenario_id.upper():
            return scenario
    raise KeyError(f"Scenario not found: {scenario_id}")
