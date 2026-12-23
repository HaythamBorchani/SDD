"""The schema of a methodology folder's meta.yaml, and the checks on the files it names."""

from __future__ import annotations

import datetime as dt
from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, ConfigDict, Field, ValidationError, model_validator

from sddbench.schemas.common import flatten


class Strict(BaseModel):
    # We own meta.yaml, so an unknown key is a typo, not an option.
    model_config = ConfigDict(extra="forbid")


class Upstream(Strict):
    source: str
    version: str
    licence: str
    checked: dt.date
    alternative: str | None = None


class Prerequisite(Strict):
    tool: str
    install: str


class Phase(Strict):
    name: str
    prompt: str
    gate: str


class CopyBody(Strict):
    from_: str = Field(alias="from")
    to: str


class GitPath(Strict):
    from_: str = Field(alias="from")
    to: str


class GitBody(Strict):
    repo: str
    ref: str
    paths: list[GitPath] = Field(min_length=1)


class RunBody(Strict):
    argv: list[str] = Field(min_length=1)
    env: dict[str, str] = Field(default_factory=dict)


class InstallStep(Strict):
    copy_: CopyBody | None = Field(default=None, alias="copy")
    git: GitBody | None = None
    run: RunBody | None = None
    agents: list[Literal["claude", "opencode"]] | None = None

    @model_validator(mode="after")
    def one_kind(self) -> InstallStep:
        if sum(body is not None for body in (self.copy_, self.git, self.run)) != 1:
            raise ValueError("an install step needs exactly one of copy, git or run")
        return self


class HeadlessStep(Strict):
    name: str
    prompt: str
    session: Literal["new", "continue"] = "new"
    repeat_until: str | None = None
    max_repeats: int = Field(default=1, ge=1)
    gate: Literal["continue", "approval", "review"] = "continue"

    @model_validator(mode="after")
    def loop_has_an_end(self) -> HeadlessStep:
        if self.max_repeats > 1 and not self.repeat_until:
            raise ValueError("a step that repeats needs repeat_until, the text that ends the loop")
        return self


class Headless(Strict):
    baseline: bool = False
    steps: list[HeadlessStep] = Field(min_length=1)

    @model_validator(mode="after")
    def starts_fresh(self) -> Headless:
        if self.steps[0].session != "new":
            raise ValueError("the first step must start a new session")
        return self


class MethodologyMeta(Strict):
    id: str
    name: str
    dossier: str
    upstream: Upstream
    prerequisites: list[Prerequisite]
    install: list[InstallStep] = Field(min_length=1)
    phases: list[Phase] = Field(min_length=1)
    deviations: list[str] = Field(default_factory=list)
    next: str
    headless: Headless | None = None


def check_methodology(folder: Path, root: Path) -> list[str]:
    """Return every problem in a methodology folder (empty when valid); `root` resolves the dossier path."""
    try:
        raw = yaml.safe_load((folder / "meta.yaml").read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        return [f"meta.yaml cannot be read: {str(exc).splitlines()[0]}"]
    try:
        meta = MethodologyMeta.model_validate(raw)
    except ValidationError as exc:
        return flatten(exc)
    problems = []
    if meta.id != folder.name:
        problems.append(f"id '{meta.id}' does not match the folder name '{folder.name}'")
    if not (root / meta.dossier).is_file():
        problems.append(f"dossier '{meta.dossier}' does not exist")
    for i, step in enumerate(meta.install):
        if step.copy_ and not (folder / "template" / step.copy_.from_).exists():
            problems.append(f"install.{i}.copy: template file '{step.copy_.from_}' does not exist")
    sheet = folder / "PROMPTS.md"
    if not sheet.is_file():
        problems.append("PROMPTS.md is missing")
    else:
        headings = [
            ln.lower() for ln in sheet.read_text(encoding="utf-8").splitlines() if ln.startswith("## ")
        ]
        problems += [
            f"phase '{p.name}' has no section in PROMPTS.md"
            for p in meta.phases
            if not any(p.name.lower() in h for h in headings)
        ]
    return problems
