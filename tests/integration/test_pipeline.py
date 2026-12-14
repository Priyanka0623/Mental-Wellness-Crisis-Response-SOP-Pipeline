from app.config import ROOT
from app.pipeline.workflow import get_scenario
from app.pipeline.orchestrator import PipelineOrchestrator
from app.providers.mock_provider import MockProvider


def test_pipeline_generates_markdown_and_json(tmp_path):
    scenario = get_scenario("SC006")
    report = PipelineOrchestrator(MockProvider(), tmp_path).run(scenario)
    assert report.category.value == "potential_immediate_emergency"
    assert report.human_review_status.value == "required"
    assert (tmp_path / "sop" / "SC006.md").exists()
    assert (tmp_path / "sop" / "SC006.json").exists()
    assert (tmp_path / "reports" / "SC006.json").exists()
