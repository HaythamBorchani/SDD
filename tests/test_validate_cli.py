import shutil
from pathlib import Path

from conftest import METHODS, REPO
from typer.testing import CliRunner

from sddbench.cli import app

runner = CliRunner()
TASKS = REPO / "tasks"


def validate(methods: Path, tasks: Path):
    return runner.invoke(app, ["validate", "--methods-dir", str(methods), "--tasks-dir", str(tasks)])


def test_repository_folders_all_pass_with_one_ok_line_each() -> None:
    result = validate(METHODS, TASKS)
    assert result.exit_code == 0, result.output
    methods = sorted(p.parent.name for p in METHODS.glob("*/meta.yaml"))
    for mid in methods:
        assert f"ok  methodology {mid}" in result.output
    assert "ok  task todo-due-dates" in result.output
    assert f"{len(methods)} methodologies and 1 tasks are valid" in result.output


def test_one_broken_methodology_fails_but_every_folder_is_listed(tmp_path: Path) -> None:
    methods = tmp_path / "methodologies"
    for mid in ("kiro", "openspec"):
        shutil.copytree(METHODS / mid, methods / mid)
    meta = methods / "kiro" / "meta.yaml"
    meta.write_text(meta.read_text(encoding="utf-8").replace("id: kiro", "id: kiro2"), encoding="utf-8")
    # Dossier paths resolve from the methodologies folder's parent, so give the copy the same dossiers.
    shutil.copytree(REPO / "docs" / "methodologies", tmp_path / "docs" / "methodologies")
    result = validate(methods, TASKS)
    assert result.exit_code == 1
    assert "FAIL methodology kiro" in result.output
    assert "kiro2" in result.output
    assert "ok  methodology openspec" in result.output
    assert "ok  task todo-due-dates" in result.output


def test_other_directories_are_checked_instead_of_the_defaults(tmp_path: Path) -> None:
    methods, tasks = tmp_path / "m", tmp_path / "t"
    methods.mkdir()
    shutil.copytree(TASKS / "todo-due-dates", tasks / "todo-due-dates")
    (tasks / "todo-due-dates" / "tests" / "test.sh").unlink()
    result = validate(methods, tasks)
    assert result.exit_code == 1
    assert "FAIL task todo-due-dates" in result.output
    assert "tests/test.sh is missing" in result.output
    assert "methodology" not in result.output.replace("methodologies", "")
