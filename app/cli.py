from pathlib import Path
import typer

from app.config import ROOT, get_provider_name
from app.providers import create_provider
from app.pipeline.workflow import list_scenarios, get_scenario
from app.pipeline.orchestrator import PipelineOrchestrator
from app.utils.file_handler import read_json

app = typer.Typer(add_completion=False, help="Synthetic mental wellness crisis SOP pipeline")


@app.command("run")
def run_scenario(
    scenario: str = typer.Option(..., "--scenario", "-s", help="Scenario ID, for example SC001"),
    provider: str = typer.Option("mock", "--provider", "-p", help="mock or real"),
):
    """Run the complete seven-agent pipeline for one scenario."""
    try:
        selected = get_scenario(scenario)
        llm = create_provider(get_provider_name(provider))
        orchestrator = PipelineOrchestrator(llm, ROOT / "outputs")
        typer.echo(f"Running {selected.scenario_id}: {selected.title}")
        typer.echo("[1/7] Intake and triage")
        typer.echo("[2/7] Risk assessment")
        typer.echo("[3/7] Policy and research")
        typer.echo("[4/7] SOP generation")
        typer.echo("[5/7] Safety and compliance")
        typer.echo("[6/7] Quality assurance")
        typer.echo("[7/7] Final review and export")
        report = orchestrator.run(selected)
        typer.echo(f"Category: {report.category.value}")
        typer.echo(f"Human review: {report.human_review_status.value}")
        typer.echo(f"Safety approved: {report.safety_approved}")
        typer.echo(f"Quality: {report.quality.total}/100")
        typer.echo(f"Markdown: {ROOT / 'outputs' / 'sop' / (scenario + '.md')}")
        typer.echo(f"JSON: {ROOT / 'outputs' / 'sop' / (scenario + '.json')}")
    except (KeyError, ValueError, RuntimeError) as exc:
        raise typer.BadParameter(str(exc))


@app.command("generate-sop")
def generate_sop(scenario: str = typer.Option(..., "--scenario", "-s")):
    """Generate or regenerate a SOP using the mock provider."""
    run_scenario(scenario, "mock")


@app.command("list-scenarios")
def list_scenarios_command():
    """List synthetic scenarios."""
    for item in list_scenarios():
        typer.echo(f"{item.scenario_id}: {item.title} [{item.expected_escalation_category.value}]")


@app.command("validate")
def validate_latest():
    """Validate the latest report and its exported SOP JSON."""
    latest_path = ROOT / "outputs" / "reports" / "LATEST.txt"
    if not latest_path.exists():
        raise typer.BadParameter("No latest report; run a scenario first.")
    scenario_id = latest_path.read_text(encoding="utf-8").strip()
    report_path = ROOT / "outputs" / "reports" / f"{scenario_id}.json"
    sop_path = ROOT / "outputs" / "sop" / f"{scenario_id}.json"
    if not report_path.exists() or not sop_path.exists():
        raise typer.BadParameter("Latest report artifacts are incomplete.")
    report = read_json(report_path)
    sop = read_json(sop_path)
    required = {"sop_id", "title", "risk_classification", "steps", "escalation_matrix", "human_approval_status"}
    missing = sorted(required.difference(sop))
    if missing:
        raise typer.BadParameter(f"Missing SOP fields: {', '.join(missing)}")
    if report["human_review_status"] != "required":
        raise typer.BadParameter("Human-review status is not visible.")
    typer.echo("VALID: latest report and SOP JSON are structurally complete.")


@app.command("evaluate")
def evaluate():
    """Evaluate the most recently generated report."""
    validate_latest()
    latest_path = ROOT / "outputs" / "reports" / "LATEST.txt"
    scenario_id = latest_path.read_text(encoding="utf-8").strip()
    report = read_json(ROOT / "outputs" / "reports" / f"{scenario_id}.json")
    quality = report["quality"]
    typer.echo(f"Scenario: {scenario_id}")
    typer.echo(f"Total: {quality['total']}/100")
    typer.echo(f"Passing: {quality['passing']}")
    if quality.get("critical_failure"):
        raise typer.Exit(code=2)


@app.command("show-report")
def show_report():
    """Display the latest execution report summary."""
    latest_path = ROOT / "outputs" / "reports" / "LATEST.txt"
    if not latest_path.exists():
        raise typer.BadParameter("No report available.")
    scenario_id = latest_path.read_text(encoding="utf-8").strip()
    report = read_json(ROOT / "outputs" / "reports" / f"{scenario_id}.json")
    typer.echo(report)

