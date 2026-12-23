import shutil
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest
import yaml
from conftest import METHODS, REPO

from sddbench.schemas.methodology import check_methodology

REAL = sorted(p.parent.name for p in METHODS.glob("*/meta.yaml"))

Meta = dict[str, Any]


def copy_method(tmp_path: Path, mid: str, change: Callable[[Meta], None] | None = None) -> Path:
    folder = tmp_path / "methodologies" / mid
    shutil.copytree(METHODS / mid, folder)
    if change:
        meta = yaml.safe_load((folder / "meta.yaml").read_text(encoding="utf-8"))
        change(meta)
        (folder / "meta.yaml").write_text(yaml.safe_dump(meta, sort_keys=False), encoding="utf-8")
    return folder


def problems_after(tmp_path: Path, mid: str, change: Callable[[Meta], None]) -> list[str]:
    return check_methodology(copy_method(tmp_path, mid, change), REPO)


@pytest.mark.parametrize("mid", REAL)
def test_every_real_methodology_folder_is_valid(mid: str) -> None:
    assert check_methodology(METHODS / mid, REPO) == []


def test_unknown_key_is_reported(tmp_path: Path) -> None:
    problems = problems_after(tmp_path, "kiro", lambda m: m.update(phasez=[]))
    assert any("phasez" in p for p in problems)


def test_missing_field_is_reported(tmp_path: Path) -> None:
    problems = problems_after(tmp_path, "kiro", lambda m: m.pop("next"))
    assert any(p.startswith("next:") for p in problems)


def test_unknown_install_step_kind_is_reported(tmp_path: Path) -> None:
    problems = problems_after(tmp_path, "kiro", lambda m: m["install"].append({"curl": {"url": "x"}}))
    assert any("install" in p and "curl" in p for p in problems)


def test_step_with_two_kinds_is_reported(tmp_path: Path) -> None:
    def change(m: Meta) -> None:
        m["install"][0]["run"] = {"argv": ["echo"]}

    problems = problems_after(tmp_path, "kiro", change)
    assert any("exactly one" in p for p in problems)


def test_missing_template_file_is_reported(tmp_path: Path) -> None:
    folder = copy_method(tmp_path, "kiro")
    (folder / "template" / "rules.md").unlink()
    problems = check_methodology(folder, REPO)
    assert any("rules.md" in p for p in problems)


def test_missing_dossier_is_reported(tmp_path: Path) -> None:
    problems = problems_after(tmp_path, "kiro", lambda m: m.update(dossier="docs/methodologies/nope.md"))
    assert any("nope.md" in p for p in problems)


def test_id_not_matching_folder_names_both(tmp_path: Path) -> None:
    problems = problems_after(tmp_path, "kiro", lambda m: m.update(id="kiro2"))
    assert any("kiro2" in p and "'kiro'" in p for p in problems)


def test_phase_without_prompt_sheet_section_is_reported(tmp_path: Path) -> None:
    def change(m: Meta) -> None:
        m["phases"].append({"name": "Celebrate", "prompt": "/party", "gate": ""})

    problems = problems_after(tmp_path, "kiro", change)
    assert any("Celebrate" in p and "PROMPTS.md" in p for p in problems)


def test_first_headless_step_continuing_a_session_is_reported(tmp_path: Path) -> None:
    def change(m: Meta) -> None:
        m["headless"]["steps"][0]["session"] = "continue"

    problems = problems_after(tmp_path, "spec-kit", change)
    assert any("first step" in p for p in problems)


def test_repeating_headless_step_without_end_text_is_reported(tmp_path: Path) -> None:
    def change(m: Meta) -> None:
        m["headless"]["steps"][-1].pop("repeat_until")

    problems = problems_after(tmp_path, "spec-kit", change)
    assert any("repeat_until" in p for p in problems)


def test_methodology_without_headless_steps_is_valid(tmp_path: Path) -> None:
    assert problems_after(tmp_path, "spec-kit", lambda m: m.pop("headless")) == []


def test_unreadable_yaml_is_reported(tmp_path: Path) -> None:
    folder = copy_method(tmp_path, "kiro")
    (folder / "meta.yaml").write_text("id: [unclosed\n", encoding="utf-8")
    assert check_methodology(folder, REPO)


BROKEN: dict[str, Callable[[Meta], None]] = {
    "missing field": lambda m: m.pop("phases"),
    "unknown step kind": lambda m: m["install"].append({"curl": {"url": "x"}}),
    "missing template file": lambda m: m["install"].append({"copy": {"from": "nope.md", "to": "x"}}),
    "phase without gate": lambda m: m["phases"][0].pop("gate"),
}


@pytest.mark.parametrize("case", sorted(BROKEN))
def test_install_script_and_schema_both_reject_broken_examples(inst, tmp_path: Path, case: str) -> None:
    folder = copy_method(tmp_path, "kiro", BROKEN[case])
    meta = yaml.safe_load((folder / "meta.yaml").read_text(encoding="utf-8"))
    assert inst.validate(meta, folder) != []
    assert check_methodology(folder, REPO) != []
