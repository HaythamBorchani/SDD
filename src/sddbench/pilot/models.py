"""Models for what the pilot reads from disk: tasks and arms' headless steps."""

from __future__ import annotations

import tomllib
from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, Field, ValidationError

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
        return [
            p
            for p in (self.folder / "tests", self.folder / "solution", self.folder / "stakeholder")
            if p.exists()
        ]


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


class HeadlessStep(BaseModel):
    name: str
    prompt: str
    session: Literal["new", "continue"] = "new"
    repeat_until: str | None = None
    max_repeats: int = Field(default=1, ge=1)


class Arm(BaseModel):
    id: str
    version: str
    baseline: bool = False
    steps: list[HeadlessStep] = Field(min_length=1)


def load_arm(methods_dir: Path, arm_id: str) -> Arm:
    path = methods_dir / arm_id / "meta.yaml"
    if not path.is_file():
        raise PilotError(f"unknown arm '{arm_id}' (no {path})")
    meta = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    headless = meta.get("headless")
    if not headless:
        raise PilotError(
            f"arm '{arm_id}' has no headless steps in its meta.yaml, so it cannot run in the pilot"
        )
    try:
        arm = Arm(
            id=arm_id,
            version=str(meta.get("upstream", {}).get("version", "")),
            steps=headless.get("steps", []),
            baseline=bool(headless.get("baseline", False)),
        )
    except ValidationError as exc:
        raise PilotError(f"arm '{arm_id}' has invalid headless steps: {exc}") from exc
    if arm.steps[0].session != "new":
        raise PilotError(f"arm '{arm_id}': the first step must start a new session")
    return arm


def render(prompt: str, brief: str, facts: str) -> str:
    # str.format would choke on the braces that skill prompts and code snippets contain.
    return prompt.replace("{brief}", brief).replace("{facts}", facts)
