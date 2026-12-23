import subprocess
import sys
from pathlib import Path

from conftest import REPO

TASK = REPO / "tasks" / "todo-due-dates"


def test_hidden_tests_all_pass_on_the_reference_solution(tmp_path: Path) -> None:
    junit = tmp_path / "junit.xml"
    done = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            str(TASK / "tests"),
            "-q",
            "-p",
            "no:cacheprovider",
            "--rootdir",
            str(TASK / "solution"),
            f"--junitxml={junit}",
        ],
        cwd=TASK / "solution",
        capture_output=True,
        text=True,
    )
    assert done.returncode == 0, done.stdout + done.stderr
    assert 'failures="0"' in junit.read_text(encoding="utf-8")
