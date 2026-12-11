import ast
import re

import pytest
import yaml

from conftest import METHODS, REPO

SOURCES = REPO / "docs" / "methodologies" / "source"


def dossier_ids() -> list[str]:
    ids = []
    for path in sorted(SOURCES.glob("*.py")):
        if path.name.startswith("_"):
            continue
        match = re.search(r'"id":\s*"([^"]+)"', path.read_text(encoding="utf-8"))
        assert match, f"{path.name} has no id"
        ids.append(match.group(1))
    return ids


def test_every_dossier_method_has_a_methodology_folder():
    missing = [mid for mid in dossier_ids() if not (METHODS / mid / "meta.yaml").is_file()]
    assert missing == []


@pytest.mark.parametrize("mid", dossier_ids())
def test_methodology_description_is_valid(inst, mid):
    meta = yaml.safe_load((METHODS / mid / "meta.yaml").read_text(encoding="utf-8"))
    assert inst.validate(meta, METHODS / mid) == []
    assert (REPO / meta["dossier"]).is_file()


@pytest.mark.parametrize("mid", dossier_ids())
def test_prompt_sheet_has_a_section_for_every_phase(mid):
    meta = yaml.safe_load((METHODS / mid / "meta.yaml").read_text(encoding="utf-8"))
    sheet = (METHODS / mid / "PROMPTS.md").read_text(encoding="utf-8")
    headings = [line.lower() for line in sheet.splitlines() if line.startswith("## ")]
    missing = [p["name"] for p in meta["phases"] if not any(p["name"].lower() in h for h in headings)]
    assert missing == []
    assert "instantiate.py" in sheet


@pytest.mark.parametrize("mid", dossier_ids())
@pytest.mark.parametrize("agent", ["claude", "opencode"])
def test_dry_run_succeeds_for_each_agent(inst, mid, agent, tmp_path, capsys):
    assert inst.main([mid, str(tmp_path / "t"), "--agent", agent, "--dry-run"]) == 0
    assert not (tmp_path / "t").exists()


def test_the_install_script_needs_only_stdlib_and_pyyaml():
    tree = ast.parse((METHODS / "instantiate.py").read_text(encoding="utf-8"))
    imported = {
        (node.module if isinstance(node, ast.ImportFrom) else alias.name).split(".")[0]
        for node in ast.walk(tree)
        if isinstance(node, (ast.Import, ast.ImportFrom))
        for alias in node.names
    }
    import sys

    assert imported - set(sys.stdlib_module_names) - {"__future__"} == {"yaml"}
