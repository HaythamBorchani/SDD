"""Command-line entry point."""

from __future__ import annotations

import logging
import os
from pathlib import Path

import typer

from sddbench.pilot.errors import PilotError

app = typer.Typer(help="SDD Bench: benchmark spec-driven development methodologies.", no_args_is_help=True)
pilot_app = typer.Typer(
    help="Docker-free pilot runs on this machine (a smoke test, not evidence).", no_args_is_help=True
)
app.add_typer(pilot_app, name="pilot")

RISK_WARNING = (
    "Warning: the agent runs on this machine with permission prompts switched off.\n"
    "It works in a temp folder, but nothing stops it from touching other files.\n"
    "Runs use your Claude Code plan's usage limits."
)


def _fail(message: str) -> None:
    typer.echo(f"error: {message.splitlines()[0]}", err=True)
    raise typer.Exit(1)


@app.command("validate")
def validate(
    methods_dir: Path = typer.Option(Path("methodologies"), help="Methodology folders."),
    tasks_dir: Path = typer.Option(Path("tasks"), help="Task folders."),
) -> None:
    """Check every methodology and task folder against its schema."""
    from sddbench.schemas import validate_all

    results = validate_all(methods_dir, tasks_dir, root=methods_dir.resolve().parent)
    for res in results:
        typer.echo(f"{'FAIL ' if res.problems else 'ok  '}{res.kind} {res.name}")
        for problem in res.problems:
            typer.echo(f"       - {problem}")
    failed = [r for r in results if r.problems]
    if failed:
        typer.echo(f"{len(failed)} of {len(results)} folders have problems.")
        raise typer.Exit(1)
    n_methods = sum(r.kind == "methodology" for r in results)
    typer.echo(f"{n_methods} methodologies and {len(results) - n_methods} tasks are valid.")


@pilot_app.command("run")
def pilot_run(
    arm: str = typer.Option(..., help="Arm id: a methodology folder with headless steps."),
    task: str = typer.Option(..., help="Task id: a folder under the tasks directory."),
    reps: int = typer.Option(1, min=1, help="Repetitions."),
    live: bool = typer.Option(False, "--live", help="Actually start the agent (uses your plan)."),
    model: str = typer.Option("claude-opus-5-5", help="Model, fixed for every arm."),
    claude_bin: str = typer.Option("claude", help="Claude Code executable."),
    methods_dir: Path = typer.Option(Path("methodologies"), help="Methodology folders."),
    tasks_dir: Path = typer.Option(Path("tasks"), help="Task folders."),
    results_dir: Path = typer.Option(Path("results"), help="Where run records go."),
    wall_cap_min: float = typer.Option(60.0, help="Wall-time cap per run, minutes."),
    cost_cap_usd: float = typer.Option(15.0, help="Token-cost cap per run, US$ at the price sheet."),
) -> None:
    """Run one arm on one task, then score it with the hidden tests."""
    from sddbench.pilot.models import load_arm, load_task
    from sddbench.pilot.prices import estimate_usd
    from sddbench.pilot.runner import RunSettings, run_once

    try:
        arm_model = load_arm(methods_dir, arm)
        load_task(tasks_dir, task)
        per_run = estimate_usd(model, baseline=arm_model.baseline)
    except PilotError as exc:
        _fail(str(exc))
        return
    typer.echo(f"Pilot: arm {arm} ({arm_model.version}), task {task}, {reps} run(s), model {model}")
    typer.echo(
        f"Estimated token cost at API prices: about ${per_run:.2f} per run, ${per_run * reps:.2f} in all"
    )
    if not live:
        typer.echo("Dry run: nothing was started. Add --live to run the agent.")
        return
    typer.echo(RISK_WARNING)
    settings = RunSettings(
        command=[claude_bin],
        methods_dir=methods_dir,
        model=model,
        token=os.environ.get("CLAUDE_CODE_OAUTH_TOKEN"),
        wall_cap_sec=wall_cap_min * 60,
        cost_cap_usd=cost_cap_usd,
    )
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    for rep in range(1, reps + 1):
        try:
            record = run_once(arm, task, rep, settings, tasks_dir=tasks_dir, results_dir=results_dir)
        except PilotError as exc:
            _fail(str(exc))
            return
        typer.echo(
            f"  run {rep}: {record.outcome}, {record.tests_passed}/{record.tests_total} hidden tests, "
            f"${record.cost_usd:.2f}, {record.wall_seconds / 60:.1f} min"
            + (" [CONTAMINATED]" if record.contaminated else "")
            + (f" ({record.message})" if record.message else "")
        )


@pilot_app.command("report")
def pilot_report(
    results_dir: Path = typer.Option(Path("results"), help="Where run records are."),
) -> None:
    """Summarize every pilot run record per arm."""
    from sddbench.pilot.record import read_records
    from sddbench.pilot.report import render_markdown

    records = read_records(results_dir) if (results_dir / "pilot").is_dir() else []
    if not records:
        typer.echo(f"No pilot runs in {results_dir / 'pilot'}.")
        return
    text = render_markdown(records)
    out = results_dir / "reports" / "pilot.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    typer.echo(text)
    typer.echo(f"Written to {out}")
