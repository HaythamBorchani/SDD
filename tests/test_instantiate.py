from pathlib import Path

import pytest
from conftest import git, write

AUTHORED_META = """
id: demo
name: Demo method
dossier: docs/methodologies/demo.md
upstream:
  source: https://example.invalid/demo
  version: "1.0"
  licence: MIT
  checked: 2026-12-11
prerequisites: []
install:
  - copy: {from: rules.md, to: "{rules_file}"}
  - copy: {from: commands/, to: "{commands_dir}/"}
  - copy: {from: claude-only.md, to: CLAUDE-ONLY.md}
    agents: [claude]
phases:
  - {name: Plan, prompt: "/plan <feature>", gate: "Plan reviewed"}
next: "Run /plan <feature>."
"""


@pytest.fixture
def methods(tmp_path: Path) -> Path:
    root = tmp_path / "methods"
    write(root / "demo" / "meta.yaml", AUTHORED_META)
    write(root / "demo" / "PROMPTS.md", "# Demo\n\n## Plan\n")
    write(root / "demo" / "template" / "rules.md", "rules\n")
    write(root / "demo" / "template" / "commands" / "plan.md", "plan\n")
    write(root / "demo" / "template" / "claude-only.md", "claude\n")
    return root


def run(inst, methods: Path, *args: str) -> int:
    return inst.main(["--methods-dir", str(methods), *args])


def test_unknown_method_fails_and_lists_available_ids(inst, methods, tmp_path, capsys):
    assert run(inst, methods, "nope", str(tmp_path / "t")) != 0
    err = capsys.readouterr().err
    assert "nope" in err and "demo" in err


def test_dry_run_prints_plan_and_writes_nothing(inst, methods, tmp_path, capsys):
    target = tmp_path / "t"
    target.mkdir()
    assert run(inst, methods, "demo", str(target), "--dry-run") == 0
    out = capsys.readouterr().out
    assert "CLAUDE.md" in out and ".claude/commands/plan.md" in out
    assert list(target.iterdir()) == []


def test_authored_template_is_copied_for_claude_and_next_step_printed(inst, methods, tmp_path, capsys):
    target = tmp_path / "t"
    assert run(inst, methods, "demo", str(target)) == 0
    assert (target / "CLAUDE.md").read_text(encoding="utf-8") == "rules\n"
    assert (target / ".claude" / "commands" / "plan.md").is_file()
    assert (target / "CLAUDE-ONLY.md").is_file()
    assert "Run /plan <feature>." in capsys.readouterr().out


def test_opencode_agent_uses_opencode_locations_and_skips_claude_only_steps(inst, methods, tmp_path):
    target = tmp_path / "t"
    assert run(inst, methods, "demo", str(target), "--agent", "opencode") == 0
    assert (target / "AGENTS.md").is_file()
    assert (target / ".opencode" / "command" / "plan.md").is_file()
    assert not (target / "CLAUDE.md").exists()
    assert not (target / "CLAUDE-ONLY.md").exists()


def test_existing_file_blocks_install_and_nothing_is_written(inst, methods, tmp_path, capsys):
    target = tmp_path / "t"
    write(target / "CLAUDE.md", "mine\n")
    assert run(inst, methods, "demo", str(target)) != 0
    assert "CLAUDE.md" in capsys.readouterr().err
    assert (target / "CLAUDE.md").read_text(encoding="utf-8") == "mine\n"
    assert not (target / ".claude").exists()


def test_force_replaces_existing_files(inst, methods, tmp_path):
    target = tmp_path / "t"
    write(target / "CLAUDE.md", "mine\n")
    assert run(inst, methods, "demo", str(target), "--force") == 0
    assert (target / "CLAUDE.md").read_text(encoding="utf-8") == "rules\n"


def test_missing_prerequisite_fails_before_writing_and_names_install_hint(inst, methods, tmp_path, capsys):
    meta = methods / "demo" / "meta.yaml"
    meta.write_text(
        meta.read_text(encoding="utf-8").replace(
            "prerequisites: []",
            "prerequisites:\n  - {tool: surely-not-a-real-tool-xyz, install: 'pip install xyz'}",
        ),
        encoding="utf-8",
    )
    target = tmp_path / "t"
    assert run(inst, methods, "demo", str(target)) != 0
    err = capsys.readouterr().err
    assert "surely-not-a-real-tool-xyz" in err and "pip install xyz" in err
    assert not target.exists()


def test_invalid_description_is_refused(inst, methods, tmp_path, capsys):
    meta = methods / "demo" / "meta.yaml"
    meta.write_text(
        meta.read_text(encoding="utf-8").replace("copy: {from: rules.md", "teleport: {from: rules.md"),
        encoding="utf-8",
    )
    assert run(inst, methods, "demo", str(tmp_path / "t")) != 0
    assert "teleport" in capsys.readouterr().err


def test_git_step_copies_listed_paths_from_pinned_ref_not_latest(inst, methods, tmp_path):
    upstream = tmp_path / "upstream"
    upstream.mkdir()
    git(upstream, "init", "-q")
    write(upstream / "skills" / "a" / "SKILL.md", "pinned\n")
    write(upstream / "other.md", "not listed\n")
    git(upstream, "add", ".")
    git(upstream, "commit", "-q", "-m", "one")
    git(upstream, "tag", "v1")
    write(upstream / "skills" / "a" / "SKILL.md", "latest\n")
    git(upstream, "commit", "-q", "-am", "two")

    write(
        methods / "fetch" / "meta.yaml",
        f"""
        id: fetch
        name: Fetch method
        dossier: docs/methodologies/fetch.md
        upstream: {{source: x, version: v1, licence: MIT, checked: 2026-12-11}}
        prerequisites: [{{tool: git, install: git-scm.com}}]
        install:
          - git:
              repo: "{upstream.as_posix()}"
              ref: v1
              paths:
                - {{from: skills/a/, to: "{{skills_dir}}/a/"}}
        phases: [{{name: Go, prompt: go, gate: ""}}]
        next: go
        """,
    )
    write(methods / "fetch" / "PROMPTS.md", "# Fetch\n\n## Go\n")
    target = tmp_path / "t"
    assert run(inst, methods, "fetch", str(target)) == 0
    assert (target / ".claude" / "skills" / "a" / "SKILL.md").read_text(encoding="utf-8") == "pinned\n"
    assert not (target / "other.md").exists()


def test_run_step_executes_in_target_with_agent_placeholder(inst, methods, tmp_path):
    write(
        methods / "runner" / "meta.yaml",
        """
        id: runner
        name: Runner
        dossier: docs/methodologies/runner.md
        upstream: {source: x, version: "1", licence: MIT, checked: 2026-12-11}
        prerequisites: [{tool: python, install: python.org}]
        install:
          - run:
              argv: [python, -c, "import os,sys; open('made-by-' + sys.argv[1], 'w').write(os.environ['FLAG'])", "{agent}"]
              env: {FLAG: "ok"}
        phases: [{name: Go, prompt: go, gate: ""}]
        next: go
        """,
    )
    write(methods / "runner" / "PROMPTS.md", "# Runner\n\n## Go\n")
    target = tmp_path / "t"
    assert run(inst, methods, "runner", str(target), "--agent", "opencode") == 0
    assert (target / "made-by-opencode").read_text() == "ok"


def test_this_repo_placeholder_points_at_the_clone_holding_the_script(inst):
    from conftest import REPO

    assert inst.resolve("{this_repo}", "claude") == REPO.as_posix()


def test_git_step_repo_placeholders_are_resolved(inst, tmp_path, capsys):
    from conftest import REPO

    assert inst.main(["dlai-template", str(tmp_path / "t"), "--dry-run"]) == 0
    out = capsys.readouterr().out
    assert REPO.as_posix() in out and "{this_repo}" not in out
