"""Prepare a workspace and drive an arm's headless steps through the agent."""

from __future__ import annotations

import importlib.util
import io
import logging
import subprocess
import sys
import tempfile
from contextlib import redirect_stderr, redirect_stdout
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from types import ModuleType
from typing import TYPE_CHECKING

from sddbench.driver.loop import DriverSettings, Execution, drive
from sddbench.driver.stakeholder import FixedReplyStakeholder
from sddbench.pilot.errors import PilotError
from sddbench.pilot.models import Arm, Task, render
from sddbench.pilot.prices import cost_usd

if TYPE_CHECKING:
    from sddbench.pilot.record import RunRecord

log = logging.getLogger(__name__)

GATE_REPLY = "Use your recommended options; I approve. Continue."
MAX_GATE_REPLIES = 2


class InstallError(PilotError):
    """The arm could not be installed into the workspace."""


@dataclass
class RunSettings:
    command: list[str]
    methods_dir: Path
    work_root: Path = field(default_factory=lambda: Path(tempfile.gettempdir()) / "sddbench-pilot")
    model: str = "claude-opus-5-5"
    token: str | None = None
    max_turns: int = 200
    wall_cap_sec: float = 3600.0
    cost_cap_usd: float = 15.0


def _load_instantiate(methods_dir: Path) -> ModuleType:
    spec = importlib.util.spec_from_file_location("sddbench_instantiate", methods_dir / "instantiate.py")
    if spec is None or spec.loader is None:
        raise InstallError(f"cannot load {methods_dir / 'instantiate.py'}")
    module = importlib.util.module_from_spec(spec)
    # Dataclasses look their module up in sys.modules while the class is being built.
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def _git(cwd: Path, *args: str) -> None:
    subprocess.run(
        ["git", "-c", "user.name=sddbench", "-c", "user.email=sddbench@example.invalid", *args],
        cwd=cwd,
        check=True,
        capture_output=True,
        text=True,
    )


def prepare_workspace(arm: Arm, task: Task, settings: RunSettings, *, run_id: str) -> Path:
    """Create `<work_root>/<run_id>/workspace` with the brief and the installed arm, committed to git."""
    workspace = settings.work_root / run_id / "workspace"
    workspace.mkdir(parents=True)
    (workspace / "BRIEF.md").write_text(task.instruction, encoding="utf-8")
    # The installer lives beside the methods; fall back to the repository's copy for test method folders.
    installer_dir = (
        settings.methods_dir
        if (settings.methods_dir / "instantiate.py").exists()
        else (Path(__file__).resolve().parents[3] / "methodologies")
    )
    instantiate = _load_instantiate(installer_dir)
    out = io.StringIO()
    with redirect_stdout(out), redirect_stderr(out):
        code = instantiate.main(
            [
                arm.id,
                str(workspace),
                "--force",
                "--methods-dir",
                str(settings.methods_dir),
            ]
        )
    if code != 0:
        raise InstallError(f"installing '{arm.id}' failed:\n{out.getvalue().strip()}")
    _git(workspace, "init", "-q")
    _git(workspace, "add", "-A")
    _git(workspace, "commit", "-q", "-m", "Start: brief and methodology")
    return workspace


def execute(arm: Arm, task: Task, workspace: Path, transcripts: Path, settings: RunSettings) -> Execution:
    """Run every headless step of `arm` in `workspace` with the fixed reply at every gate."""
    driver = DriverSettings(
        command=settings.command,
        model=settings.model,
        token=settings.token,
        max_turns=settings.max_turns,
        wall_cap_sec=settings.wall_cap_sec,
        cost_cap_usd=settings.cost_cap_usd,
        cost_of=lambda usage: cost_usd(usage, settings.model),
        max_question_replies_per_step=MAX_GATE_REPLIES,
    )
    return drive(
        arm.steps,
        render=lambda prompt: render(prompt, task.instruction, task.facts),
        workspace=workspace,
        transcripts=transcripts,
        settings=driver,
        stakeholder=FixedReplyStakeholder(GATE_REPLY),
    )


def _runner_commit() -> str:
    done = subprocess.run(
        ["git", "rev-parse", "--short", "HEAD"],
        cwd=Path(__file__).resolve().parent,
        capture_output=True,
        text=True,
    )
    return done.stdout.strip() or "unknown"


def run_once(
    arm_id: str, task_id: str, rep: int, settings: RunSettings, *, tasks_dir: Path, results_dir: Path
) -> RunRecord:
    """Install, drive, score and record one run."""
    from sddbench.pilot.models import load_arm, load_task
    from sddbench.pilot.record import RunRecord, write_record
    from sddbench.pilot.scoring import is_contaminated, score

    arm = load_arm(settings.methods_dir, arm_id)
    task = load_task(tasks_dir, task_id)
    started = datetime.now(UTC)
    run_id = f"{started:%Y%m%dT%H%M%SZ}-{arm_id}-{task_id}-r{rep}"
    run_dir = settings.work_root / run_id
    transcripts = run_dir / "transcripts"
    execution = Execution()
    workspace = run_dir / "workspace"
    try:
        workspace = prepare_workspace(arm, task, settings, run_id=run_id)
        execution = execute(arm, task, workspace, transcripts, settings)
    except InstallError as exc:
        execution.outcome, execution.message = "infra_failure", str(exc)
    passed = total = 0
    contaminated = False
    if execution.outcome != "infra_failure":
        result = score(workspace, task, run_dir / "score")
        passed, total = result.passed, result.total
        contaminated = is_contaminated(sorted(transcripts.glob("*.jsonl")), task)
    usage = execution.usage
    record = RunRecord(
        run_id=run_id,
        arm=arm.id,
        arm_version=arm.version,
        task=task.id,
        rep=rep,
        outcome=execution.outcome,
        message=execution.message,
        started_at=started.isoformat(),
        wall_seconds=round(execution.wall_seconds, 1),
        model=execution.model or settings.model,
        agent_version=execution.agent_version,
        runner_commit=_runner_commit(),
        gate_reply=GATE_REPLY,
        calls=execution.calls,
        tokens={
            "input": usage.input,
            "cache_write": usage.cache_write,
            "cache_read": usage.cache_read,
            "output": usage.output,
        },
        cost_usd=round(cost_usd(usage, settings.model), 4),
        turns=sum(c.num_turns for c in execution.calls),
        interventions=execution.interventions,
        corrective_interventions=execution.corrective_interventions,
        stakeholder_turns=execution.stakeholder_turns,
        exchanges=execution.exchanges,
        tests_passed=passed,
        tests_total=total,
        partial_credit=round(passed / total, 4) if total else 0.0,
        resolved=total > 0 and passed == total,
        contaminated=contaminated,
        workspace=str(workspace),
        transcripts_dir=str(transcripts),
    )
    write_record(record, results_dir)
    log.info("run %s: %s, %d/%d hidden tests", run_id, record.outcome, passed, total)
    return record
