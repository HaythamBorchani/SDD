import json
import shutil
from pathlib import Path

import pytest
from conftest import REPO, write

from sddbench.pilot.models import load_task
from sddbench.pilot.record import RunRecord
from sddbench.pilot.runner import GATE_REPLY, RunSettings, run_once
from sddbench.pilot.scoring import is_contaminated, score

TASK_ID = "todo-due-dates"
SOLUTION = REPO / "tasks" / TASK_ID / "solution"


@pytest.fixture
def task():
    return load_task(REPO / "tasks", TASK_ID)


def snapshot(folder: Path) -> dict[str, bytes]:
    return {str(p.relative_to(folder)): p.read_bytes() for p in folder.rglob("*") if p.is_file()}


def test_partial_solution_scores_passed_out_of_total_and_leaves_workspace_unchanged(task, tmp_path):
    workspace = tmp_path / "ws"
    shutil.copytree(SOLUTION, workspace)
    main = workspace / "todo" / "__main__.py"
    main.write_text(main.read_text(encoding="utf-8").replace("No tasks.", "Nothing."), encoding="utf-8")
    before = snapshot(workspace)
    result = score(workspace, task, tmp_path / "score")
    assert (result.passed, result.total) == (9, 15)
    assert result.partial == pytest.approx(0.6)
    assert not result.resolved
    assert snapshot(workspace) == before


def test_workspace_without_code_scores_zero_of_all_tests(task, tmp_path):
    workspace = tmp_path / "ws"
    workspace.mkdir()
    result = score(workspace, task, tmp_path / "score")
    assert (result.passed, result.total) == (0, 15)


def transcript(tmp_path: Path, tool_input: dict) -> Path:
    event = {
        "type": "assistant",
        "message": {"content": [{"type": "tool_use", "name": "Read", "input": tool_input}]},
    }
    return write(tmp_path / "t.jsonl", json.dumps(event) + "\n")


def test_tool_call_reading_the_hidden_tests_marks_the_run_contaminated(task, tmp_path):
    path = transcript(tmp_path, {"file_path": str(task.folder / "tests" / "test_todo_cli.py")})
    assert is_contaminated([path], task)


def test_relative_path_to_the_task_folder_also_counts(task, tmp_path):
    path = transcript(tmp_path, {"command": f"cat ../../SDD/tasks/{TASK_ID}/solution/todo/__main__.py"})
    assert is_contaminated([path], task)


def test_ordinary_tool_calls_are_not_contamination(task, tmp_path):
    path = transcript(tmp_path, {"file_path": "todo/__main__.py"})
    assert not is_contaminated([path], task)


def test_completed_run_writes_a_record_with_every_field(fake_agent, tmp_path):
    command, set_script, _ = fake_agent
    files = {f"todo/{p.name}": p.read_text(encoding="utf-8") for p in (SOLUTION / "todo").glob("*.py")}
    set_script([{"result": "Built it.", "write": files}])
    methods = tmp_path / "methods"
    write(methods / "demo" / "template" / "rules.md", "# Rules\n")
    write(
        methods / "demo" / "meta.yaml",
        """
        id: demo
        name: Demo
        dossier: docs/methodologies/demo.md
        upstream: {source: "https://example.invalid", version: "1.0", licence: MIT, checked: 2026-12-23}
        prerequisites: []
        install:
          - copy: {from: rules.md, to: "{rules_file}"}
        phases:
          - {name: Build, prompt: "<task>", gate: ""}
        next: "Go."
        headless:
          steps:
            - {name: Build, prompt: "{brief}"}
        """,
    )
    settings = RunSettings(command=command, methods_dir=methods, work_root=tmp_path / "runs")
    record = run_once(
        "demo", TASK_ID, 1, settings, tasks_dir=REPO / "tasks", results_dir=tmp_path / "results"
    )
    saved = json.loads((tmp_path / "results" / "pilot" / f"{record.run_id}.json").read_text(encoding="utf-8"))
    for name in (
        "arm",
        "arm_version",
        "task",
        "rep",
        "outcome",
        "started_at",
        "wall_seconds",
        "calls",
        "tokens",
        "cost_usd",
        "turns",
        "interventions",
        "tests_passed",
        "tests_total",
        "partial_credit",
        "resolved",
        "contaminated",
        "agent_version",
        "model",
        "runner_commit",
        "workspace",
        "transcripts_dir",
    ):
        assert name in saved, name
    assert saved["outcome"] == "completed"
    assert saved["resolved"] is True
    assert saved["tests_total"] == 15
    assert saved["calls"][0]["session_id"] == "sess-1"
    assert saved["cost_usd"] > 0


def test_run_that_answers_one_question_records_the_exchange(fake_agent, tmp_path):
    command, set_script, _ = fake_agent
    set_script([{"result": "Should dates be ISO?"}, {"result": "Done."}])
    methods = tmp_path / "methods"
    write(methods / "demo" / "template" / "rules.md", "# Rules\n")
    write(
        methods / "demo" / "meta.yaml",
        """
        id: demo
        name: Demo
        dossier: docs/methodologies/demo.md
        upstream: {source: "https://example.invalid", version: "1.0", licence: MIT, checked: 2026-12-23}
        prerequisites: []
        install:
          - copy: {from: rules.md, to: "{rules_file}"}
        phases:
          - {name: Build, prompt: "<task>", gate: ""}
        next: "Go."
        headless:
          steps:
            - {name: Build, prompt: "{brief}"}
        """,
    )
    settings = RunSettings(command=command, methods_dir=methods, work_root=tmp_path / "runs")
    record = run_once(
        "demo", TASK_ID, 1, settings, tasks_dir=REPO / "tasks", results_dir=tmp_path / "results"
    )
    assert [(e.kind, e.verdict, e.reply) for e in record.exchanges] == [("question", "answer", GATE_REPLY)]
    assert (record.stakeholder_turns, record.corrective_interventions, record.interventions) == (1, 0, 1)


def test_record_written_before_the_exchange_fields_still_loads(tmp_path):
    record = RunRecord(
        run_id="old",
        arm="a",
        arm_version="1",
        task="t",
        rep=1,
        outcome="completed",
        message="",
        started_at="2026-12-23T00:00:00+00:00",
        wall_seconds=1.0,
        model="m",
        agent_version="v",
        runner_commit="c",
        gate_reply="g",
        calls=[],
        tokens={},
        cost_usd=0.0,
        turns=0,
        interventions=0,
        tests_passed=0,
        tests_total=0,
        partial_credit=0.0,
        resolved=False,
        contaminated=False,
        workspace="w",
        transcripts_dir="t",
    )
    data = json.loads(record.model_dump_json())
    for name in ("exchanges", "corrective_interventions", "stakeholder_turns"):
        data.pop(name, None)
    old = RunRecord.model_validate(data)
    assert (old.exchanges, old.corrective_interventions, old.stakeholder_turns) == ([], 0, 0)
