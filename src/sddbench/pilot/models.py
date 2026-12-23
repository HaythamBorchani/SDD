"""Models for what the pilot reads from disk: tasks and arms' headless steps."""

from __future__ import annotations

import tomllib
from pathlib import Path

from pydantic import BaseModel, ValidationError

from sddbench.pilot.errors import PilotError


class Task(BaseModel):
    id: str
    folder: Path
    instruction: str
    facts: str
    agent_timeout_sec: float

    @property
    def tests_dir(self) -> Path:
        return self.folder / "tests"

    @property
    def hidden_dirs(self) -> list[Path]:
        """Folders the agent must never see."""
        return [p for p in (self.folder / "tests", self.folder / "solution", self.folder / "stakeholder")
                if p.exists()]


def load_task(tasks_dir: Path, task_id: str) -> Task:
    folder = tasks_dir / task_id
    if not folder.is_dir():
        raise PilotError(f"unknown task '{task_id}' (no folder {folder})")
    for name in ("task.toml", "instruction.md", "tests"):
        if not (folder / name).exists():
            raise PilotError(f"task '{task_id}' has no {name}")
    try:
        meta = tomllib.loads((folder / "task.toml").read_text(encoding="utf-8"))
        return Task(
            id=meta["metadata"]["id"],
            folder=folder,
            instruction=(folder / "instruction.md").read_text(encoding="utf-8"),
            facts=meta["metadata"]["facts"],
            agent_timeout_sec=meta.get("agent", {}).get("timeout_sec", 3600.0),
        )
    except (KeyError, tomllib.TOMLDecodeError, ValidationError) as exc:
        raise PilotError(f"task '{task_id}' has an invalid task.toml: {exc}") from exc
