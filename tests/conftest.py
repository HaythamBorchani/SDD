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
        cwd=cwd, check=True, capture_output=True, text=True,
    )
    return out.stdout.strip()
