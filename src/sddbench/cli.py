"""Command-line entry point."""

import typer

app = typer.Typer(help="SDD Bench: benchmark spec-driven development methodologies.", no_args_is_help=True)
pilot_app = typer.Typer(help="Docker-free pilot runs on this machine (a smoke test, not evidence).")
app.add_typer(pilot_app, name="pilot")


@pilot_app.callback()
def pilot() -> None:
    """Docker-free pilot runs on this machine."""
