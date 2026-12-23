import importlib.util
import subprocess
import sys
import textwrap
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
METHODS = REPO / "methodologies"


def _load_instantiate():
    spec = importlib.util.spec_from_file_location("instantiate", METHODS / "instantiate.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["instantiate"] = module
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="session")
def inst():
    return _load_instantiate()


def write(path: Path, text: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(textwrap.dedent(text).lstrip(), encoding="utf-8")
    return path


def git(cwd: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *args],
        cwd=cwd,
        check=True,
        capture_output=True,
        text=True,
    )
    return out.stdout.strip()


FAKE_CLAUDE = Path(__file__).resolve().parent / "fixtures" / "fake_claude.py"


@pytest.fixture
def fake_agent(tmp_path, monkeypatch):
    """Point the agent at the fake CLI; returns (command, set_script, read_log)."""
    import json

    script = tmp_path / "fake-script.json"
    log = tmp_path / "fake-log.jsonl"
    monkeypatch.setenv("FAKE_CLAUDE_SCRIPT", str(script))
    monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
    script.write_text(json.dumps([{}]), encoding="utf-8")

    def set_script(turns):
        script.write_text(json.dumps(turns), encoding="utf-8")

    def read_log():
        if not log.exists():
            return []
        return [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]

    return [sys.executable, str(FAKE_CLAUDE)], set_script, read_log
