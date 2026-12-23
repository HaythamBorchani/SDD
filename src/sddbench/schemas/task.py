"""The schema of a benchmark task folder in Harbor's layout."""

from __future__ import annotations

import re
import tomllib
from pathlib import Path

from pydantic import BaseModel, ConfigDict, Field, ValidationError

from sddbench.schemas.common import flatten


class Open(BaseModel):
    # task.toml belongs to Harbor, which defines more settings than we read.
    model_config = ConfigDict(extra="allow")


class Metadata(Open):
    id: str
    facts: str = Field(min_length=1)


class Timeouts(Open):
    timeout_sec: float = Field(gt=0)


class TaskToml(Open):
    version: str
    metadata: Metadata
    agent: Timeouts
    verifier: Timeouts


def read_task_toml(folder: Path) -> TaskToml:
    """Parse a task's task.toml; raises ValueError (TOML) or ValidationError (schema)."""
    return TaskToml.model_validate(tomllib.loads((folder / "task.toml").read_text(encoding="utf-8")))


def _non_empty(path: Path) -> bool:
    return path.is_file() and bool(path.read_text(encoding="utf-8").strip())


STEP = re.compile(r"step-(\d+)")


def _check_steps(folder: Path) -> list[str]:
    steps = folder / "steps"
    if not steps.is_dir():
        return []
    numbers = {int(m.group(1)) for p in steps.iterdir() if p.is_dir() and (m := STEP.fullmatch(p.name))}
    problems = [
        f"steps/step-{n} is missing" for n in range(1, max(numbers, default=0) + 1) if n not in numbers
    ]
    problems += [
        f"steps/step-{n} has no instruction.md, or it is empty"
        for n in sorted(numbers)
        if not _non_empty(steps / f"step-{n}" / "instruction.md")
    ]
    return problems


def check_task(folder: Path) -> list[str]:
    """Return every problem in a task folder (empty when valid)."""
    problems = []
    if not (folder / "task.toml").is_file():
        problems.append("task.toml is missing")
    else:
        try:
            meta = read_task_toml(folder)
            if meta.metadata.id != folder.name:
                problems.append(
                    f"metadata id '{meta.metadata.id}' does not match the folder name '{folder.name}'"
                )
        except tomllib.TOMLDecodeError as exc:
            problems.append(f"task.toml cannot be read: {exc}")
        except ValidationError as exc:
            problems += flatten(exc)
    if not _non_empty(folder / "instruction.md"):
        problems.append("instruction.md is missing or empty")
    for required in ("environment/Dockerfile", "tests/test.sh"):
        if not (folder / required).is_file():
            problems.append(f"{required} is missing")
    return problems + _check_steps(folder)
