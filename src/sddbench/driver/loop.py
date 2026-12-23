"""Run a methodology's headless steps through the agent, routing gates to a stakeholder."""

from __future__ import annotations

import re
import subprocess
import time
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field

from sddbench.driver.backend import AgentResult, AgentStartError, Usage, call_agent
from sddbench.driver.stakeholder import GateReply, GateRequest, Stakeholder, StakeholderError
from sddbench.schemas.methodology import HeadlessStep

LIMIT_PATTERN = re.compile(r"usage limit|rate limit|limit reached|overloaded", re.IGNORECASE)
MESSAGE_LOG_CHARS = 2000

Outcome = Literal["completed", "cap_hit", "agent_error", "infra_failure"]


@dataclass
class DriverSettings:
    command: list[str]
    model: str = "claude-opus-5-5"
    token: str | None = None
    max_turns: int = 200
    wall_cap_sec: float = 3600.0
    cost_cap_usd: float = 15.0
    cost_of: Callable[[Usage], float] = lambda usage: 0.0
    # The protocol has no per-step limit; the pilot sets one.
    max_question_replies_per_step: int | None = None
    max_corrective: int = 8
    max_stakeholder_turns: int = 60
    artifact_file_limit: int = 100_000
    artifact_total_limit: int = 400_000


class Call(BaseModel):
    step: str
    kind: Literal["step", "gate_reply"]
    session_id: str
    num_turns: int
    duration_ms: int
    is_error: bool
    subtype: str
    input_tokens: int
    cache_write_tokens: int
    cache_read_tokens: int
    output_tokens: int
    reported_cost_usd: float | None
    transcript: str


class Exchange(BaseModel):
    step: str
    kind: Literal["question", "approval", "review"]
    message: str
    verdict: str
    reply: str = ""
    facts: list[str] = Field(default_factory=list)
    reason: str = ""


@dataclass
class Execution:
    outcome: Outcome = "completed"
    message: str = ""
    calls: list[Call] = field(default_factory=list)
    exchanges: list[Exchange] = field(default_factory=list)
    interventions: int = 0
    corrective_interventions: int = 0
    stakeholder_turns: int = 0
    usage: Usage = field(default_factory=Usage)
    model: str = ""
    agent_version: str = ""
    wall_seconds: float = 0.0


class Stop(Exception):
    """Ends the run with an outcome; the work so far is kept."""

    def __init__(self, outcome: Outcome, message: str) -> None:
        super().__init__(message)
        self.outcome = outcome
        self.message = message


def asks(text: str) -> bool:
    return text.rstrip().endswith("?")


def _changed_files(workspace: Path) -> list[str]:
    done = subprocess.run(
        ["git", "status", "--porcelain", "--untracked-files=all", "-z"],
        cwd=workspace,
        capture_output=True,
        text=True,
    )
    if done.returncode != 0:
        return sorted(
            p.relative_to(workspace).as_posix()
            for p in workspace.rglob("*")
            if p.is_file() and ".git" not in p.parts
        )
    paths = []
    for entry in done.stdout.split("\0"):
        if len(entry) > 3 and entry[:2] != " D" and entry[0] != "D":
            paths.append(entry[3:])
    return sorted(p for p in paths if (workspace / p).is_file())


def collect_artifacts(workspace: Path, file_limit: int, total_limit: int) -> dict[str, str]:
    """Text of every file changed since the workspace's first commit, cut to the limits."""
    artifacts: dict[str, str] = {}
    budget = total_limit
    for rel in _changed_files(workspace):
        if budget <= 0:
            artifacts[rel] = "[left out: request size limit reached]"
            continue
        data = (workspace / rel).read_bytes()
        if b"\0" in data[:8192]:
            artifacts[rel] = "[binary file]"
            continue
        limit = min(file_limit, budget)
        text = data[:limit].decode("utf-8", errors="replace").replace("\r\n", "\n")
        if len(data) > limit:
            text += f"\n[cut at {limit} bytes]"
        artifacts[rel] = text
        budget -= min(len(data), limit)
    return artifacts


def drive(
    steps: list[HeadlessStep],
    *,
    render: Callable[[str], str],
    workspace: Path,
    transcripts: Path,
    settings: DriverSettings,
    stakeholder: Stakeholder,
) -> Execution:
    """Run every step in `workspace`, answering through `stakeholder` and enforcing the caps."""
    run = Execution()
    started = time.monotonic()
    rejections: Counter[str] = Counter()

    def call(step: str, kind: Literal["step", "gate_reply"], prompt: str, resume: str | None) -> AgentResult:
        remaining = settings.wall_cap_sec - (time.monotonic() - started)
        result = call_agent(
            settings.command,
            prompt=prompt,
            cwd=workspace,
            transcript=transcripts / f"{len(run.calls) + 1:02d}.jsonl",
            model=settings.model,
            max_turns=settings.max_turns,
            timeout=max(remaining, 1.0),
            resume=resume,
            token=settings.token,
        )
        run.usage.add(result.usage)
        run.model = run.model or result.model
        run.agent_version = run.agent_version or result.agent_version
        run.calls.append(
            Call(
                step=step,
                kind=kind,
                session_id=result.session_id,
                num_turns=result.num_turns,
                duration_ms=result.duration_ms,
                is_error=result.is_error,
                subtype=result.subtype,
                input_tokens=result.usage.input,
                cache_write_tokens=result.usage.cache_write,
                cache_read_tokens=result.usage.cache_read,
                output_tokens=result.usage.output,
                reported_cost_usd=result.reported_cost_usd,
                transcript=str(result.transcript),
            )
        )
        check(result)
        return result

    def check(result: AgentResult) -> None:
        if result.subtype == "timeout" or time.monotonic() - started > settings.wall_cap_sec:
            raise Stop("cap_hit", f"wall time cap of {settings.wall_cap_sec:.0f} s reached")
        if result.is_error and LIMIT_PATTERN.search(result.text):
            raise Stop("infra_failure", f"usage limit: {result.text[:200]}")
        if result.is_error:
            raise Stop("agent_error", f"{result.subtype}: {result.text[:200]}")
        if settings.cost_of(run.usage) > settings.cost_cap_usd:
            raise Stop("cap_hit", f"cost cap of ${settings.cost_cap_usd:.2f} reached")

    def ask(request: GateRequest) -> GateReply:
        if run.stakeholder_turns >= settings.max_stakeholder_turns:
            raise Stop("cap_hit", f"guard of {settings.max_stakeholder_turns} stakeholder turns reached")
        try:
            reply = stakeholder.respond(request)
        except StakeholderError as exc:
            raise Stop("infra_failure", str(exc)) from exc
        run.stakeholder_turns += 1
        run.exchanges.append(
            Exchange(
                step=request.step,
                kind=request.kind,
                message=request.message[:MESSAGE_LOG_CHARS],
                verdict=reply.verdict,
                reply=reply.text,
                facts=reply.facts,
                reason=reply.reason,
            )
        )
        return reply

    def answer_questions(step: HeadlessStep, result: AgentResult) -> AgentResult:
        replies = 0
        limit = settings.max_question_replies_per_step
        while asks(result.text) and (limit is None or replies < limit):
            reply = ask(GateRequest(step=step.name, kind="question", message=result.text))
            run.interventions += 1
            replies += 1
            result = call(step.name, "gate_reply", reply.text, result.session_id)
        return result

    def approve(step: HeadlessStep, result: AgentResult) -> None:
        while True:
            artifacts = collect_artifacts(
                workspace, settings.artifact_file_limit, settings.artifact_total_limit
            )
            reply = ask(
                GateRequest(step=step.name, kind="approval", message=result.text, artifacts=artifacts)
            )
            if reply.verdict == "approve":
                return
            run.corrective_interventions += 1
            rejections[step.name] += 1
            if rejections[step.name] >= 3:
                raise Stop("cap_hit", f"gate '{step.name}' rejected three times")
            if run.corrective_interventions > settings.max_corrective:
                raise Stop("cap_hit", f"cap of {settings.max_corrective} corrective interventions reached")
            run.interventions += 1
            result = call(step.name, "gate_reply", f"Changes requested: {reply.text}", result.session_id)
            result = answer_questions(step, result)

    session: str | None = None
    try:
        for step in steps:
            for _ in range(step.max_repeats):
                resume = session if step.session == "continue" else None
                result = call(step.name, "step", render(step.prompt), resume)
                session = result.session_id
                result = answer_questions(step, result)
                if step.repeat_until is None or re.search(step.repeat_until, result.text):
                    break
            if step.gate == "approval":
                approve(step, result)
            elif step.gate == "review":
                run.exchanges.append(
                    Exchange(
                        step=step.name,
                        kind="review",
                        message=result.text[:MESSAGE_LOG_CHARS],
                        verdict="logged",
                    )
                )
    except Stop as stop:
        run.outcome, run.message = stop.outcome, stop.message
    except AgentStartError as exc:
        run.outcome, run.message = "infra_failure", str(exc)
    finally:
        run.wall_seconds = time.monotonic() - started
    return run
