import os
import subprocess
import sys
from pathlib import Path

import pytest

# The project under test is the folder pytest was started from.
PROJECT = Path.cwd()
TODAY = "2026-12-24"


@pytest.fixture
def todo(tmp_path):
    store = tmp_path / "store.json"

    def run(*args, today=TODAY):
        env = {**os.environ, "TODO_FILE": str(store), "TODO_TODAY": today}
        env["PYTHONPATH"] = str(PROJECT) + os.pathsep + env.get("PYTHONPATH", "")
        return subprocess.run(
            [sys.executable, "-m", "todo", *args],
            cwd=tmp_path,
            env=env,
            capture_output=True,
            text=True,
            timeout=30,
        )

    return run


def lines(result):
    return [line.rstrip() for line in result.stdout.strip().splitlines()]


def test_add_prints_the_new_id_and_title(todo):
    result = todo("add", "Buy milk")
    assert result.returncode == 0
    assert lines(result) == ["Added 1: Buy milk"]


def test_ids_increase_by_one(todo):
    todo("add", "First")
    assert lines(todo("add", "Second")) == ["Added 2: Second"]


def test_list_with_no_tasks_says_so(todo):
    result = todo("list")
    assert result.returncode == 0
    assert lines(result) == ["No tasks."]


def test_list_shows_open_tasks_with_due_dates_sorted_by_id(todo):
    todo("add", "Pay rent", "--due", "2026-12-31")
    todo("add", "Call mum")
    assert lines(todo("list")) == ["1 [ ] Pay rent (due 2026-12-31)", "2 [ ] Call mum"]


def test_tasks_persist_between_invocations(todo):
    todo("add", "Water plants")
    todo("add", "Read book")
    assert len(lines(todo("list"))) == 2


def test_done_marks_the_task_and_prints_it(todo):
    todo("add", "Buy milk")
    result = todo("done", "1")
    assert result.returncode == 0
    assert lines(result) == ["Done 1: Buy milk"]


def test_list_hides_done_tasks_and_list_all_shows_them(todo):
    todo("add", "Buy milk")
    todo("add", "Call mum")
    todo("done", "1")
    assert lines(todo("list")) == ["2 [ ] Call mum"]
    assert lines(todo("list", "--all")) == ["1 [x] Buy milk", "2 [ ] Call mum"]


def test_overdue_shows_only_open_tasks_due_before_today(todo):
    todo("add", "Late", "--due", "2026-12-23")
    todo("add", "Today", "--due", TODAY)
    todo("add", "Later", "--due", "2027-01-05")
    todo("add", "No date")
    todo("add", "Late but done", "--due", "2026-12-01")
    todo("done", "5")
    assert lines(todo("list", "--overdue")) == ["1 [ ] Late (due 2026-12-23)"]


def test_overdue_with_nothing_late_says_no_tasks(todo):
    todo("add", "Later", "--due", "2027-01-05")
    assert lines(todo("list", "--overdue")) == ["No tasks."]


def test_overdue_follows_the_configured_today(todo):
    todo("add", "Report", "--due", "2026-12-24")
    assert lines(todo("list", "--overdue", today="2026-12-25")) == ["1 [ ] Report (due 2026-12-24)"]


@pytest.mark.parametrize("due", ["2026-02-30", "24/12/2026", "tomorrow"])
def test_invalid_due_date_is_rejected_and_nothing_is_stored(todo, due):
    result = todo("add", "Bad", "--due", due)
    assert result.returncode == 2
    assert result.stderr.strip()
    assert lines(todo("list")) == ["No tasks."]


def test_empty_title_is_rejected(todo):
    result = todo("add", "")
    assert result.returncode == 2
    assert lines(todo("list")) == ["No tasks."]


def test_done_with_an_unknown_id_fails(todo):
    assert todo("add", "Buy milk").returncode == 0
    result = todo("done", "7")
    assert result.returncode == 1
    assert result.stderr.strip()
