from app.pipeline.workflow import list_scenarios, get_scenario


def test_ten_synthetic_scenarios():
    scenarios = list_scenarios()
    assert len(scenarios) >= 10


def test_scenario_lookup():
    scenario = get_scenario("SC001")
    assert scenario.scenario_id == "SC001"
