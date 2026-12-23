import shutil
from pathlib import Path

import pytest
from conftest import REPO, write

from sddbench.driver.backend import Usage
from sddbench.pilot.models import load_arm, load_task
from sddbench.pilot.prices import cost_usd, estimate_usd
from sddbench.pilot.runner import GATE_REPLY, RunSettings, execute, prepare_workspace

ARM_META = """
id: demo
name: Demo arm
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
"""


@pytest.fixture
def methods(tmp_path: Path) -> Path:
    root = tmp_path / "methods"
    write(root / "demo" / "template" / "rules.md", "# Rules\n")
    return root


def arm_with(methods: Path, steps: str):
    write(methods / "demo" / "meta.yaml", ARM_META + steps)
    return load_arm(methods, "demo")


@pytest.fixture
def task():
    return load_task(REPO / "tasks", "todo-due-dates")


@pytest.fixture
def settings(fake_agent, methods: Path, tmp_path: Path) -> RunSettings:
    command, _, _ = fake_agent
    return RunSettings(
        command=command,
        methods_dir=methods,
        work_root=tmp_path / "runs",
        model="claude-opus-5-5",
        cost_cap_usd=15.0,
        wall_cap_sec=600.0,
    )


def run(arm, task, settings, tmp_path):
    workspace = tmp_path / "ws"
    workspace.mkdir(exist_ok=True)
    return execute(arm, task, workspace, tmp_path / "transcripts", settings)


def test_steps_run_in_order_with_new_and_continued_sessions(methods, task, settings, fake_agent, tmp_path):
    _, _, read_log = fake_agent
    arm = arm_with(
        methods,
        """
    - {name: One, prompt: "Plan {brief}"}
    - {name: Two, prompt: "Facts {facts}", session: continue}
    - {name: Three, prompt: "Build"}
""",
    )
    result = run(arm, task, settings, tmp_path)
    calls = read_log()
    assert [c["session"] for c in calls] == ["sess-1", "sess-1", "sess-3"]
    assert "--resume" in calls[1]["argv"] and "--resume" not in calls[2]["argv"]
    assert calls[0]["prompt"].startswith("Plan # Todo list")
    assert "standard library" in calls[1]["prompt"]
    assert result.outcome == "completed"
    assert [c.step for c in result.calls] == ["One", "Two", "Three"]


def test_repeat_step_runs_its_maximum_when_the_pattern_never_matches(
    methods, task, settings, fake_agent, tmp_path
):
    _, set_script, read_log = fake_agent
    set_script([{"result": "Still diverging."}])
    arm = arm_with(
        methods, '    - {name: Loop, prompt: "Converge", repeat_until: "Converged", max_repeats: 3}\n'
    )
    result = run(arm, task, settings, tmp_path)
    assert len(read_log()) == 3
    assert result.outcome == "completed"


def test_repeat_step_stops_when_the_pattern_matches(methods, task, settings, fake_agent, tmp_path):
    _, set_script, read_log = fake_agent
    set_script([{"result": "Not yet."}, {"result": "Converged."}])
    arm = arm_with(
        methods, '    - {name: Loop, prompt: "Converge", repeat_until: "Converged", max_repeats: 3}\n'
    )
    run(arm, task, settings, tmp_path)
    assert len(read_log()) == 2


def test_question_gets_the_fixed_reply_at_most_twice(methods, task, settings, fake_agent, tmp_path):
    _, set_script, read_log = fake_agent
    set_script([{"result": "Shall I go ahead?"}])
    arm = arm_with(methods, '    - {name: Ask, prompt: "Start"}\n    - {name: Next, prompt: "Then"}\n')
    result = run(arm, task, settings, tmp_path)
    calls = read_log()
    assert [c["prompt"] for c in calls[:3]] == ["Start", GATE_REPLY, GATE_REPLY]
    assert calls[1]["session"] == calls[0]["session"]
    assert calls[3]["prompt"] == "Then"
    assert result.interventions == 4


def test_cost_cap_stops_further_steps(methods, task, settings, fake_agent, tmp_path):
    _, _, read_log = fake_agent
    settings.cost_cap_usd = 0.000001
    arm = arm_with(methods, '    - {name: One, prompt: "A"}\n    - {name: Two, prompt: "B"}\n')
    result = run(arm, task, settings, tmp_path)
    assert len(read_log()) == 1
    assert result.outcome == "cap_hit"


def test_usage_limit_is_an_infrastructure_failure(methods, task, settings, fake_agent, tmp_path):
    _, set_script, _ = fake_agent
    set_script(
        [{"is_error": True, "subtype": "success", "result": "Claude AI usage limit reached|1767225600"}]
    )
    arm = arm_with(methods, '    - {name: One, prompt: "A"}\n')
    assert run(arm, task, settings, tmp_path).outcome == "infra_failure"


def test_agent_that_cannot_start_is_an_infrastructure_failure(methods, task, settings, tmp_path):
    settings.command = ["no-such-claude-binary"]
    arm = arm_with(methods, '    - {name: One, prompt: "A"}\n')
    assert run(arm, task, settings, tmp_path).outcome == "infra_failure"


def test_agent_error_stops_the_run(methods, task, settings, fake_agent, tmp_path):
    _, set_script, read_log = fake_agent
    set_script([{"is_error": True, "subtype": "error_during_execution", "result": "crashed"}])
    arm = arm_with(methods, '    - {name: One, prompt: "A"}\n    - {name: Two, prompt: "B"}\n')
    assert run(arm, task, settings, tmp_path).outcome == "agent_error"
    assert len(read_log()) == 1


def test_workspace_holds_brief_and_arm_but_no_hidden_file(methods, task, settings):
    arm = arm_with(methods, '    - {name: One, prompt: "A"}\n')
    workspace = prepare_workspace(arm, task, settings, run_id="r1")
    assert not workspace.resolve().is_relative_to(REPO)
    assert (workspace / "BRIEF.md").read_text(encoding="utf-8") == task.instruction
    assert (workspace / "CLAUDE.md").is_file()
    assert (workspace / ".git").is_dir()
    hidden = {p.name for d in task.hidden_dirs for p in d.rglob("*") if p.is_file()}
    present = {p.name for p in workspace.rglob("*") if p.is_file() and ".git" not in p.parts}
    assert hidden.isdisjoint(present)
    shutil.rmtree(workspace.parent, ignore_errors=True)


def test_cost_uses_the_fixed_price_sheet():
    usage = Usage(input=1_000_000, cache_write=1_000_000, cache_read=1_000_000, output=1_000_000)
    assert cost_usd(usage, "claude-opus-5-5") == pytest.approx(4.0 + 5.0 + 0.20 + 20.0)


def test_estimate_is_higher_for_a_method_arm_than_for_the_baseline():
    assert estimate_usd("claude-opus-5-5", baseline=False) == pytest.approx(
        1.4 * estimate_usd("claude-opus-5-5", baseline=True)
    )
