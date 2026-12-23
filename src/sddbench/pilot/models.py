"""Models for what the pilot reads from disk: tasks and arms' headless steps."""

from __future__ import annotations

import tomllib
from pathlib import Path

import yaml
from pydantic import BaseModel, Field, ValidationError

from sddbench.pilot.errors import PilotError
from sddbench.schemas.methodology import Headless, HeadlessStep
from sddbench.schemas.task import read_task_toml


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
        meta = read_task_toml(folder)
    except (tomllib.TOMLDecodeError, ValidationError) as exc:
        raise PilotError(f"task '{task_id}' has an invalid task.toml: {exc}") from exc
    return Task(
        id=meta.metadata.id,
        folder=folder,
        instruction=(folder / "instruction.md").read_text(encoding="utf-8"),
        facts=meta.metadata.facts,
        agent_timeout_sec=meta.agent.timeout_sec,
    )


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
    if not meta.get("headless"):
        raise PilotError(
            f"arm '{arm_id}' has no headless steps in its meta.yaml, so it cannot run in the pilot"
        )
    try:
        section = Headless.model_validate(meta["headless"])
    except ValidationError as exc:
        if "first step" in str(exc):
            raise PilotError(f"arm '{arm_id}': the first step must start a new session") from exc
        raise PilotError(f"arm '{arm_id}' has invalid headless steps: {exc}") from exc
    version = str(meta.get("upstream", {}).get("version", ""))
    return Arm(id=arm_id, version=version, baseline=section.baseline, steps=section.steps)


def render(prompt: str, brief: str, facts: str) -> str:
    # str.format would choke on the braces that skill prompts and code snippets contain.
    return prompt.replace("{brief}", brief).replace("{facts}", facts)
