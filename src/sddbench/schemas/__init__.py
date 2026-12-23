"""Schemas for the folders that define a benchmark: methodologies and tasks."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Literal

from sddbench.schemas.methodology import check_methodology
from sddbench.schemas.task import check_task


@dataclass
class FolderResult:
    kind: Literal["methodology", "task"]
    name: str
    problems: list[str] = field(default_factory=list)


def validate_all(methods_dir: Path, tasks_dir: Path, root: Path) -> list[FolderResult]:
    """Check every methodology and task folder; `root` resolves paths such as dossiers."""
    results = [
        FolderResult("methodology", p.parent.name, check_methodology(p.parent, root))
        for p in sorted(methods_dir.glob("*/meta.yaml"))
    ]
    if tasks_dir.is_dir():
        results += [
            FolderResult("task", p.name, check_task(p))
            for p in sorted(tasks_dir.iterdir())
            if p.is_dir() and not p.name.startswith((".", "_"))
        ]
    return results


__all__ = ["FolderResult", "check_methodology", "check_task", "validate_all"]
