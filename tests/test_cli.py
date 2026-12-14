from typer.testing import CliRunner
from app.cli import app


runner = CliRunner()


def test_help():
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "Synthetic mental wellness crisis SOP pipeline" in result.stdout


def test_list_scenarios():
    result = runner.invoke(app, ["list-scenarios"])
    assert result.exit_code == 0
    assert "SC001" in result.stdout


def test_run_mock_scenario():
    result = runner.invoke(app, ["run", "--scenario", "SC001", "--provider", "mock"])
    assert result.exit_code == 0
    assert "Human review" in result.stdout
