"""Score a finished workspace with the hidden tests, and check transcripts for peeking."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from sddbench.pilot.models import Task

HIDDEN_FOLDER = ".hidden_tests"


@dataclass
class TestScore:
    passed: int
    total: int
    output_tail: str

    @property
    def partial(self) -> float:
        return self.passed / self.total if self.total else 0.0

    @property
    def resolved(self) -> bool:
        return self.total > 0 and self.passed == self.total


def _pytest(args: list[str], cwd: Path, timeout: float) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "pytest", *args, "-p", "no:cacheprovider", "--rootdir", str(cwd)],
        cwd=cwd,
        capture_output=True,
        text=True,
        timeout=timeout,
    )


def _expected_total(task: Task, scratch: Path, timeout: float) -> int:
    # Counted on the hidden tests alone, so a crash in the agent's code can't shrink the denominator.
    scratch.mkdir(parents=True, exist_ok=True)
    done = _pytest([str(task.tests_dir), "--collect-only", "-q"], scratch, timeout)
    return sum(1 for line in done.stdout.splitlines() if "::" in line)


def score(workspace: Path, task: Task, score_dir: Path, timeout: float = 300.0) -> TestScore:
    """Copy `workspace` to `score_dir`, add the hidden tests there and run them."""
    shutil.copytree(workspace, score_dir, ignore=shutil.ignore_patterns(".git"))
    shutil.copytree(task.tests_dir, score_dir / HIDDEN_FOLDER)
    junit = score_dir.parent / f"{score_dir.name}-junit.xml"
    done = _pytest([HIDDEN_FOLDER, "-q", f"--junitxml={junit}"], score_dir, timeout)
    ran = failed = 0
    if junit.exists():
        root = ET.parse(junit).getroot()
        for suite in root.iter("testsuite"):
            ran += int(suite.get("tests", 0)) - int(suite.get("skipped", 0))
            failed += int(suite.get("failures", 0)) + int(suite.get("errors", 0))
    total = max(ran, _expected_total(task, score_dir.parent / f"{score_dir.name}-collect", timeout))
    return TestScore(
        passed=max(ran - failed, 0), total=total, output_tail=(done.stdout + done.stderr)[-3000:]
    )


def _tool_inputs(transcript: Path) -> list[str]:
    inputs = []
    for line in transcript.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        content: Any = event.get("message", {}).get("content") if isinstance(event, dict) else None
        for block in content if isinstance(content, list) else []:
            if isinstance(block, dict) and block.get("type") == "tool_use":
                inputs.append(json.dumps(block.get("input", {})).replace("\\\\", "/"))
    return inputs


def is_contaminated(transcripts: list[Path], task: Task) -> bool:
    """True when any tool call named the task's folder in the repository."""
    needles = {task.folder.resolve().as_posix().lower(), f"tasks/{task.id}".lower()}
    pattern = re.compile("|".join(re.escape(n) for n in needles))
    return any(pattern.search(text.lower()) for t in transcripts if t.exists() for text in _tool_inputs(t))
