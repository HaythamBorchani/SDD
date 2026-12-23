from pathlib import Path

import pytest
from conftest import git

from sddbench.driver.loop import DriverSettings, drive
from sddbench.driver.stakeholder import GateReply, GateRequest, StakeholderError
from sddbench.schemas.methodology import Headless


class Scripted:
    """A stakeholder that plays back replies in order and keeps every request."""

    def __init__(self, *replies: GateReply) -> None:
        self.replies = list(replies)
        self.requests: list[GateRequest] = []

    def respond(self, request: GateRequest) -> GateReply:
        self.requests.append(request)
        return self.replies.pop(0) if len(self.replies) > 1 else self.replies[0]


class Down:
    def respond(self, request: GateRequest) -> GateReply:
        raise StakeholderError("stakeholder service at http://host:1/gate failed: refused")


ANSWER = GateReply(verdict="answer", text="Use ISO dates.", facts=["F2"])
APPROVE = GateReply(verdict="approve")
REJECT = GateReply(verdict="reject", text="Due dates must be optional.", reason="contradicts", facts=["F3"])


def steps(*items: dict[str, object]) -> Headless:
    return Headless.model_validate({"steps": list(items)})


@pytest.fixture
def settings(fake_agent) -> DriverSettings:
    command, _, _ = fake_agent
    return DriverSettings(command=command, model="claude-opus-5-5", wall_cap_sec=600.0)


@pytest.fixture
def workspace(tmp_path: Path) -> Path:
    ws = tmp_path / "ws"
    ws.mkdir()
    (ws / "BRIEF.md").write_text("brief", encoding="utf-8")
    git(ws, "init", "-q")
    git(ws, "add", "-A")
    git(ws, "commit", "-q", "-m", "start")
    return ws


def go(section: Headless, workspace: Path, settings: DriverSettings, stakeholder: object):
    return drive(
        section.steps,
        render=lambda prompt: prompt,
        workspace=workspace,
        transcripts=workspace.parent / "transcripts",
        settings=settings,
        stakeholder=stakeholder,  # type: ignore[arg-type]
    )


def test_question_is_answered_in_the_same_session_and_logged(fake_agent, workspace, settings):
    _, set_script, read_log = fake_agent
    set_script([{"result": "Should dates be ISO?"}, {"result": "Done."}])
    who = Scripted(ANSWER)
    run = go(steps({"name": "Specify", "prompt": "spec"}), workspace, settings, who)
    calls = read_log()
    assert len(calls) == 2
    assert calls[1]["prompt"] == "Use ISO dates."
    assert calls[1]["session"] == calls[0]["session"]
    assert who.requests[0].kind == "question" and who.requests[0].message == "Should dates be ISO?"
    assert [(e.kind, e.verdict, e.facts) for e in run.exchanges] == [("question", "answer", ["F2"])]
    assert (run.stakeholder_turns, run.interventions, run.corrective_interventions) == (1, 1, 0)
    assert run.outcome == "completed"


def test_per_step_question_limit_is_respected(fake_agent, workspace, settings):
    _, set_script, read_log = fake_agent
    set_script([{"result": "Why?"}])
    settings.max_question_replies_per_step = 2
    run = go(
        steps({"name": "A", "prompt": "a"}, {"name": "B", "prompt": "b"}),
        workspace,
        settings,
        Scripted(ANSWER),
    )
    assert len(read_log()) == 6
    assert run.outcome == "completed"
    assert run.stakeholder_turns == 4


def test_approval_on_the_first_request_makes_no_agent_call(fake_agent, workspace, settings):
    _, set_script, read_log = fake_agent
    set_script([{"result": "Spec written.", "write": {"spec.md": "# Spec\n"}}])
    who = Scripted(APPROVE)
    run = go(steps({"name": "Specify", "prompt": "spec", "gate": "approval"}), workspace, settings, who)
    assert len(read_log()) == 1
    assert who.requests[0].kind == "approval"
    assert who.requests[0].artifacts == {"spec.md": "# Spec\n"}
    assert [(e.kind, e.verdict) for e in run.exchanges] == [("approval", "approve")]
    assert (run.stakeholder_turns, run.interventions) == (1, 0)


def test_rejection_is_sent_back_and_counted_as_one_correction(fake_agent, workspace, settings):
    _, set_script, read_log = fake_agent
    set_script([{"result": "Spec written."}, {"result": "Fixed."}])
    run = go(
        steps({"name": "Specify", "prompt": "spec", "gate": "approval"}, {"name": "Build", "prompt": "b"}),
        workspace,
        settings,
        Scripted(REJECT, APPROVE),
    )
    calls = read_log()
    assert len(calls) == 3
    assert "Due dates must be optional." in calls[1]["prompt"]
    assert calls[1]["session"] == calls[0]["session"]
    assert run.corrective_interventions == 1
    assert [e.verdict for e in run.exchanges] == ["reject", "approve"]
    assert run.exchanges[0].reason == "contradicts"
    assert run.outcome == "completed"


def test_third_rejection_at_one_gate_ends_the_run(fake_agent, workspace, settings):
    _, set_script, _ = fake_agent
    set_script([{"result": "Spec written."}])
    run = go(
        steps({"name": "Specify", "prompt": "spec", "gate": "approval"}),
        workspace,
        settings,
        Scripted(REJECT),
    )
    assert run.outcome == "cap_hit"
    assert "Specify" in run.message and "three" in run.message
    assert run.corrective_interventions == 3


def test_corrective_cap_ends_the_run(fake_agent, workspace, settings):
    _, set_script, read_log = fake_agent
    set_script([{"result": "Spec written."}])
    settings.max_corrective = 1
    run = go(
        steps({"name": "Specify", "prompt": "spec", "gate": "approval"}),
        workspace,
        settings,
        Scripted(REJECT),
    )
    assert run.outcome == "cap_hit"
    assert "corrective" in run.message
    assert len(read_log()) == 2


def test_stakeholder_turn_guard_ends_the_run(fake_agent, workspace, settings):
    _, set_script, _ = fake_agent
    set_script([{"result": "Why?"}])
    settings.max_stakeholder_turns = 3
    run = go(steps({"name": "A", "prompt": "a"}), workspace, settings, Scripted(ANSWER))
    assert run.outcome == "cap_hit"
    assert "stakeholder turns" in run.message
    assert run.stakeholder_turns == 3
    assert run.interventions == 3


def test_review_gate_is_logged_without_any_call(fake_agent, workspace, settings):
    _, set_script, read_log = fake_agent
    set_script([{"result": "Tasks done."}])
    who = Scripted(APPROVE)
    run = go(steps({"name": "Tasks", "prompt": "t", "gate": "review"}), workspace, settings, who)
    assert len(read_log()) == 1
    assert who.requests == []
    assert [(e.kind, e.step) for e in run.exchanges] == [("review", "Tasks")]
    assert run.stakeholder_turns == 0


def test_large_changed_files_are_cut_for_the_approver(fake_agent, workspace, settings):
    _, set_script, _ = fake_agent
    set_script([{"result": "Done.", "write": {"big.txt": "x" * 50, "small.md": "ok"}}])
    settings.artifact_file_limit = 10
    who = Scripted(APPROVE)
    go(steps({"name": "S", "prompt": "s", "gate": "approval"}), workspace, settings, who)
    artifacts = who.requests[0].artifacts
    assert artifacts["small.md"] == "ok"
    assert artifacts["big.txt"].startswith("x" * 10)
    assert "[cut at 10 bytes]" in artifacts["big.txt"]


def test_unreachable_stakeholder_is_an_infrastructure_failure(fake_agent, workspace, settings):
    _, set_script, _ = fake_agent
    set_script([{"result": "Which format?"}])
    run = go(steps({"name": "A", "prompt": "a"}), workspace, settings, Down())
    assert run.outcome == "infra_failure"
    assert "http://host:1/gate" in run.message


def test_gate_defaults_to_continue_and_rejects_unknown_values() -> None:
    assert steps({"name": "A", "prompt": "a"}).steps[0].gate == "continue"
    with pytest.raises(ValueError):
        steps({"name": "A", "prompt": "a", "gate": "vote"})
