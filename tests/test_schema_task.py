import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from conftest import REPO

from sddbench.schemas.task import check_task

TASKS = REPO / "tasks"
PILOT = TASKS / "todo-due-dates"
REAL = sorted(p.name for p in TASKS.iterdir() if p.is_dir() and not p.name.startswith((".", "_")))


def copy_task(tmp_path: Path, name: str = "todo-due-dates") -> Path:
    folder = tmp_path / name
    shutil.copytree(PILOT, folder, ignore=shutil.ignore_patterns("__pycache__"))
    toml = folder / "task.toml"
    toml.write_text(
        toml.read_text(encoding="utf-8").replace('"todo-due-dates"', f'"{name}"'), encoding="utf-8"
    )
    return folder


def edit_toml(folder: Path, old: str, new: str) -> None:
    toml = folder / "task.toml"
    text = toml.read_text(encoding="utf-8")
    assert old in text
    toml.write_text(text.replace(old, new), encoding="utf-8")


@pytest.mark.parametrize("name", REAL)
def test_every_real_task_folder_is_valid(name: str) -> None:
    assert check_task(TASKS / name) == []


def test_missing_verifier_script_is_reported(tmp_path: Path) -> None:
    folder = copy_task(tmp_path)
    (folder / "tests" / "test.sh").unlink()
    assert any("tests/test.sh" in p for p in check_task(folder))


def test_missing_dockerfile_is_reported(tmp_path: Path) -> None:
    folder = copy_task(tmp_path)
    shutil.rmtree(folder / "environment")
    assert any("environment/Dockerfile" in p for p in check_task(folder))


def test_empty_instruction_is_reported(tmp_path: Path) -> None:
    folder = copy_task(tmp_path)
    (folder / "instruction.md").write_text("  \n", encoding="utf-8")
    assert any("instruction.md" in p for p in check_task(folder))


def test_missing_facts_are_reported(tmp_path: Path) -> None:
    folder = copy_task(tmp_path)
    toml = folder / "task.toml"
    lines = [ln for ln in toml.read_text(encoding="utf-8").splitlines() if not ln.startswith("facts")]
    toml.write_text("\n".join(lines), encoding="utf-8")
    assert any("facts" in p for p in check_task(folder))


def test_id_not_matching_folder_names_both(tmp_path: Path) -> None:
    folder = copy_task(tmp_path, "renamed")
    edit_toml(folder, 'id = "renamed"', 'id = "other"')
    assert any("'other'" in p and "'renamed'" in p for p in check_task(folder))


def test_non_positive_timeout_is_reported(tmp_path: Path) -> None:
    folder = copy_task(tmp_path)
    edit_toml(folder, "[verifier]\ntimeout_sec = 300.0", "[verifier]\ntimeout_sec = 0")
    assert any(p.startswith("verifier.timeout_sec") for p in check_task(folder))


def test_unreadable_toml_is_reported(tmp_path: Path) -> None:
    folder = copy_task(tmp_path)
    (folder / "task.toml").write_text("[metadata\n", encoding="utf-8")
    assert any("task.toml" in p for p in check_task(folder))


def test_harbor_settings_we_do_not_read_are_accepted(tmp_path: Path) -> None:
    folder = copy_task(tmp_path)
    with (folder / "task.toml").open("a", encoding="utf-8") as f:
        f.write("\n[environment]\ncpus = 4\nmemory_mb = 8192\nallow_internet = false\n")
    edit_toml(folder, 'kind = "greenfield"', 'kind = "greenfield"\nauthor = "someone"')
    assert check_task(folder) == []


def add_step(folder: Path, n: int, instruction: str = "Change something.") -> None:
    step = folder / "steps" / f"step-{n}"
    step.mkdir(parents=True)
    (step / "instruction.md").write_text(instruction, encoding="utf-8")


def test_contiguous_chain_is_valid(tmp_path: Path) -> None:
    folder = copy_task(tmp_path)
    add_step(folder, 1)
    add_step(folder, 2)
    assert check_task(folder) == []


def test_gap_in_a_chain_names_the_missing_step(tmp_path: Path) -> None:
    folder = copy_task(tmp_path)
    add_step(folder, 1)
    add_step(folder, 3)
    assert any("step-2" in p for p in check_task(folder))


def test_chain_step_without_instruction_is_reported(tmp_path: Path) -> None:
    folder = copy_task(tmp_path)
    add_step(folder, 1, instruction="")
    assert any("step-1" in p and "instruction" in p for p in check_task(folder))


# The verifier runs in Harbor's container; here it runs on the host through bash with its paths redirected.
BASH = shutil.which("bash")


def run_verifier(app: Path, logs: Path) -> float:
    env = {
        **os.environ,
        "APP_DIR": str(app),
        "TESTS_DIR": str(PILOT / "tests"),
        "LOGS_DIR": str(logs),
        "PYTHON": sys.executable,
    }
    script = (PILOT / "tests" / "test.sh").read_text(encoding="utf-8")
    subprocess.run([str(BASH), "-s"], input=script, env=env, text=True, capture_output=True, timeout=300)
    return float((logs / "reward.txt").read_text(encoding="utf-8").strip())


@pytest.mark.skipif(BASH is None, reason="bash is not available")
def test_verifier_rewards_the_reference_solution_with_one(tmp_path: Path) -> None:
    app = tmp_path / "app"
    shutil.copytree(PILOT / "solution", app, ignore=shutil.ignore_patterns("__pycache__"))
    assert run_verifier(app, tmp_path / "logs") == 1.0


@pytest.mark.skipif(BASH is None, reason="bash is not available")
def test_verifier_rewards_an_empty_workspace_with_zero(tmp_path: Path) -> None:
    app = tmp_path / "app"
    app.mkdir()
    assert run_verifier(app, tmp_path / "logs") == 0.0
