import shutil
from pathlib import Path

import pytest

from conftest import REPO
from sddbench.pilot.errors import PilotError
from sddbench.pilot.models import load_task

TASKS = REPO / "tasks"


def test_pilot_task_loads_with_its_brief_facts_and_hidden_folders() -> None:
    task = load_task(TASKS, "todo-due-dates")
    assert task.id == "todo-due-dates"
    assert "python -m todo" in task.instruction
    assert "standard library" in task.facts
    assert task.tests_dir == TASKS / "todo-due-dates" / "tests"
    assert task.hidden_dirs == [TASKS / "todo-due-dates" / "tests", TASKS / "todo-due-dates" / "solution"]


def test_task_folder_without_a_brief_is_rejected(tmp_path: Path) -> None:
    shutil.copytree(TASKS / "todo-due-dates", tmp_path / "broken")
    (tmp_path / "broken" / "instruction.md").unlink()
    with pytest.raises(PilotError, match="instruction.md"):
        load_task(tmp_path, "broken")


def test_unknown_task_is_rejected_with_its_name() -> None:
    with pytest.raises(PilotError, match="no-such-task"):
        load_task(TASKS, "no-such-task")
