from pathlib import Path

from conftest import METHODS, REPO
from typer.testing import CliRunner

from sddbench.cli import app
from sddbench.pilot.record import RunRecord, write_record

runner = CliRunner()


def pilot_run(tmp_path: Path, *args: str):
    return runner.invoke(
        app,
        [
            "pilot",
            "run",
            "--methods-dir",
            str(METHODS),
            "--tasks-dir",
            str(REPO / "tasks"),
            "--results-dir",
            str(tmp_path / "results"),
            *args,
        ],
    )


def test_without_live_the_plan_and_estimate_are_printed_and_nothing_runs(fake_agent, tmp_path):
    _, _, read_log = fake_agent
    result = pilot_run(tmp_path, "--arm", "no-spec", "--task", "todo-due-dates", "--reps", "2")
    assert result.exit_code == 0, result.output
    assert "no-spec" in result.output and "todo-due-dates" in result.output
    assert "$" in result.output
    assert "--live" in result.output
    assert read_log() == []
    assert not (tmp_path / "results").exists()


def test_unknown_arm_exits_with_one_line(tmp_path):
    result = pilot_run(tmp_path, "--arm", "no-such-arm", "--task", "todo-due-dates")
    assert result.exit_code != 0
    assert "no-such-arm" in result.output
    assert len(result.output.strip().splitlines()) == 1


def test_unknown_task_exits_with_one_line(tmp_path):
    result = pilot_run(tmp_path, "--arm", "no-spec", "--task", "no-such-task")
    assert result.exit_code != 0
    assert "no-such-task" in result.output
    assert len(result.output.strip().splitlines()) == 1


def record(run_id: str, outcome: str, partial: float) -> RunRecord:
    return RunRecord(
        run_id=run_id,
        arm="openspec",
        arm_version="v2.3.0",
        task="todo-due-dates",
        rep=1,
        outcome=outcome,
        message="",
        started_at="2026-12-23T10:00:00+00:00",
        wall_seconds=600.0,
        model="claude-opus-5-5",
        agent_version="9.9.9",
        runner_commit="abc",
        gate_reply="ok",
        calls=[],
        tokens={"input": 1, "cache_write": 0, "cache_read": 0, "output": 1},
        cost_usd=2.0,
        turns=10,
        interventions=1,
        tests_passed=int(partial * 10),
        tests_total=10,
        partial_credit=partial,
        resolved=partial == 1.0,
        contaminated=False,
        workspace="w",
        transcripts_dir="t",
    )


def test_report_counts_scored_runs_and_infrastructure_failures_separately(tmp_path):
    results = tmp_path / "results"
    for i, (outcome, partial) in enumerate(
        [("completed", 1.0), ("completed", 0.5), ("cap_hit", 0.0), ("infra_failure", 0.0)]
    ):
        write_record(record(f"r{i}", outcome, partial), results)
    result = runner.invoke(app, ["pilot", "report", "--results-dir", str(results)])
    assert result.exit_code == 0, result.output
    row = next(line for line in result.output.splitlines() if line.startswith("| openspec"))
    cells = [c.strip() for c in row.strip("|").split("|")]
    assert cells[2] == "3"
    assert cells[3] == "1"
    assert cells[4] == "0.50 ± 0.50"
    assert cells[5] == "1/3"
    assert (results / "reports" / "pilot.md").is_file()


def test_report_with_no_records_says_so(tmp_path):
    result = runner.invoke(app, ["pilot", "report", "--results-dir", str(tmp_path / "results")])
    assert result.exit_code == 0
    assert "No pilot runs" in result.output
