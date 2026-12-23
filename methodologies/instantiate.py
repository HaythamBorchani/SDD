"""Install a spec-driven development methodology into a repository.

    python methodologies/instantiate.py --list
    python methodologies/instantiate.py <method> <target> [--agent claude|opencode] [--dry-run] [--force]

Each methodology folder next to this script holds a meta.yaml that describes the method as data
(upstream pin, prerequisites, install steps, phases) and a PROMPTS.md prompt sheet. Install steps are:

    copy: {from: <path in template/>, to: <path in target>}          trailing "/" copies a folder
    git:  {repo: <url>, ref: <tag or commit>, paths: [{from, to}]}   files fetched at the pinned ref
                                                                     ({this_repo} = this clone)
    run:  {argv: [...], env: {...}}                                  an upstream installer, run in target

Everything is checked first (description, prerequisites, existing files); nothing is written unless
every check passes. Requires Python 3.11+ and PyYAML.
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent

AGENT_PATHS = {
    "claude": {
        "{agent}": "claude",
        "{rules_file}": "CLAUDE.md",
        "{skills_dir}": ".claude/skills",
        "{commands_dir}": ".claude/commands",
        "{skills_agent}": "claude-code",
    },
    "opencode": {
        "{agent}": "opencode",
        "{rules_file}": "AGENTS.md",
        "{skills_dir}": ".opencode/skills",
        "{commands_dir}": ".opencode/command",
        "{skills_agent}": "opencode",
    },
}
STEP_KINDS = ("copy", "git", "run")
REQUIRED = ("id", "name", "dossier", "upstream", "prerequisites", "install", "phases", "next")
UPSTREAM_REQUIRED = ("source", "version", "licence", "checked")


class InstallError(Exception):
    """A problem that stops the install before anything is written."""


# ---------- loading and validation ----------


def available(methods_dir: Path) -> list[str]:
    return sorted(p.parent.name for p in methods_dir.glob("*/meta.yaml"))


def load(methods_dir: Path, method: str) -> dict:
    meta_path = methods_dir / method / "meta.yaml"
    if not meta_path.is_file():
        raise InstallError(
            f"unknown methodology '{method}'. Available: {', '.join(available(methods_dir)) or 'none'}"
        )
    meta = yaml.safe_load(meta_path.read_text(encoding="utf-8"))
    problems = validate(meta, methods_dir / method)
    if problems:
        raise InstallError(f"{meta_path} is invalid:\n  - " + "\n  - ".join(problems))
    return meta


def validate(meta: object, folder: Path) -> list[str]:
    """Return every problem found in a methodology description (empty list when valid)."""
    if not isinstance(meta, dict):
        return ["meta.yaml must be a mapping"]
    problems = [f"missing field '{key}'" for key in REQUIRED if key not in meta]
    if problems:
        return problems
    if meta["id"] != folder.name:
        problems.append(f"id '{meta['id']}' does not match folder name '{folder.name}'")
    upstream = meta["upstream"]
    if not isinstance(upstream, dict):
        problems.append("'upstream' must be a mapping")
    else:
        problems += [f"upstream is missing '{k}'" for k in UPSTREAM_REQUIRED if k not in upstream]
    if not isinstance(meta["prerequisites"], list):
        problems.append("'prerequisites' must be a list")
    else:
        for i, pre in enumerate(meta["prerequisites"]):
            if not (isinstance(pre, dict) and pre.get("tool") and "install" in pre):
                problems.append(f"prerequisite {i + 1} needs 'tool' and 'install'")
    if not isinstance(meta["phases"], list) or not meta["phases"]:
        problems.append("'phases' must be a non-empty list")
    else:
        for i, phase in enumerate(meta["phases"]):
            if not (isinstance(phase, dict) and all(k in phase for k in ("name", "prompt", "gate"))):
                problems.append(f"phase {i + 1} needs 'name', 'prompt' and 'gate'")
    if not isinstance(meta["install"], list) or not meta["install"]:
        problems.append("'install' must be a non-empty list")
        return problems
    for i, step in enumerate(meta["install"], 1):
        problems += [f"install step {i}: {p}" for p in _validate_step(step, folder)]
    return problems


def _validate_step(step: object, folder: Path) -> list[str]:
    if not isinstance(step, dict):
        return ["must be a mapping"]
    kinds = [k for k in step if k != "agents"]
    if len(kinds) != 1 or kinds[0] not in STEP_KINDS:
        return [f"unknown step type {kinds}; use one of {', '.join(STEP_KINDS)}"]
    kind, body = kinds[0], step[kinds[0]]
    problems = []
    agents = step.get("agents", list(AGENT_PATHS))
    if not isinstance(agents, list) or not set(agents) <= set(AGENT_PATHS):
        problems.append(f"'agents' must list some of {', '.join(AGENT_PATHS)}")
    if not isinstance(body, dict):
        return problems + [f"'{kind}' must be a mapping"]
    if kind == "copy":
        if not body.get("from") or not body.get("to"):
            problems.append("copy needs 'from' and 'to'")
        elif not (folder / "template" / body["from"]).exists():
            problems.append(f"template file '{body['from']}' does not exist")
    elif kind == "git":
        if not body.get("repo") or not body.get("ref"):
            problems.append("git needs 'repo' and 'ref'")
        paths = body.get("paths")
        if (
            not isinstance(paths, list)
            or not paths
            or not all(isinstance(p, dict) and p.get("from") and p.get("to") for p in paths)
        ):
            problems.append("git needs 'paths', a list of {from, to}")
    elif kind == "run":
        argv = body.get("argv")
        if not isinstance(argv, list) or not argv or not all(isinstance(a, str) for a in argv):
            problems.append("run needs 'argv', a non-empty list of strings")
        if not isinstance(body.get("env", {}), dict):
            problems.append("run 'env' must be a mapping")
    return problems


# ---------- planning ----------


@dataclass
class Plan:
    writes: list[tuple[str, Path]] = field(default_factory=list)  # (target-relative path, source file)
    steps: list[tuple[str, object]] = field(
        default_factory=list
    )  # ordered ("write", idx) / ("run", (argv, env))
    tools: dict[str, str] = field(default_factory=dict)  # tool -> install hint
    notes: list[str] = field(default_factory=list)


def resolve(text: str, agent: str) -> str:
    """Replace agent placeholders, and {this_repo} with the clone this script lives in."""
    for token, value in AGENT_PATHS[agent].items():
        text = text.replace(token, value)
    return text.replace("{this_repo}", HERE.parent.as_posix())


def _add_tree(plan: Plan, src: Path, dest: str) -> None:
    """Queue src (a file, or a folder when dest ends with '/') for writing at dest."""
    if src.is_dir():
        for f in sorted(p for p in src.rglob("*") if p.is_file() and ".git" not in p.relative_to(src).parts):
            plan.steps.append(("write", len(plan.writes)))
            plan.writes.append((dest.rstrip("/") + "/" + f.relative_to(src).as_posix(), f))
    else:
        rel = dest + src.name if dest.endswith("/") else dest
        plan.steps.append(("write", len(plan.writes)))
        plan.writes.append((rel, src))


def _fetch(repo: str, ref: str, into: Path) -> None:
    def g(*args: str) -> None:
        done = subprocess.run(["git", *args], cwd=into, capture_output=True, text=True)
        if done.returncode != 0:
            raise InstallError(f"git {' '.join(args)} failed:\n{done.stderr.strip()}")

    into.mkdir(parents=True, exist_ok=True)
    g("init", "-q")
    g("fetch", "-q", "--depth", "1", repo, ref)
    g("-c", "advice.detachedHead=false", "checkout", "-q", "FETCH_HEAD")


def make_plan(meta: dict, folder: Path, agent: str, workdir: Path | None) -> Plan:
    """Build the ordered list of actions. Git sources are fetched into workdir (skipped when None)."""
    plan = Plan()
    for pre in meta["prerequisites"]:
        plan.tools[pre["tool"]] = pre["install"]
    for i, step in enumerate(meta["install"]):
        if agent not in step.get("agents", list(AGENT_PATHS)):
            continue
        kind = next(k for k in step if k != "agents")
        body = step[kind]
        if kind == "copy":
            _add_tree(plan, folder / "template" / body["from"], resolve(body["to"], agent))
        elif kind == "git":
            plan.tools.setdefault("git", "https://git-scm.com/downloads")
            repo = resolve(body["repo"], agent)
            label = f"{repo} @ {body['ref']}"
            if workdir is None:
                for p in body["paths"]:
                    plan.notes.append(f"fetch {label}: {p['from']} -> {resolve(p['to'], agent)}")
                continue
            checkout = workdir / f"git-{i}"
            _fetch(repo, str(body["ref"]), checkout)
            for p in body["paths"]:
                src = checkout / p["from"].rstrip("/")
                if not src.exists():
                    raise InstallError(f"'{p['from']}' not found in {label}")
                _add_tree(plan, src, resolve(p["to"], agent))
        else:
            argv = [resolve(a, agent) for a in body["argv"]]
            plan.tools.setdefault(argv[0], f"install '{argv[0]}' and make sure it is on PATH")
            plan.steps.append(("run", (argv, {k: str(v) for k, v in body.get("env", {}).items()})))
    return plan


# ---------- execution ----------


def missing_tools(plan: Plan) -> list[str]:
    return [f"{tool} (install: {hint})" for tool, hint in plan.tools.items() if shutil.which(tool) is None]


def conflicts(plan: Plan, target: Path) -> list[str]:
    return sorted({rel for rel, _ in plan.writes if (target / rel).exists()})


def describe(plan: Plan) -> list[str]:
    lines = []
    for kind, item in plan.steps:
        if kind == "write":
            rel, src = plan.writes[item]
            lines.append(f"  write {rel}")
        else:
            argv, env = item
            prefix = " ".join(f"{k}={v}" for k, v in env.items())
            lines.append(f"  run   {(prefix + ' ') if prefix else ''}{' '.join(argv)}")
    return lines + [f"  {n}" for n in plan.notes]


def execute(plan: Plan, target: Path) -> None:
    target.mkdir(parents=True, exist_ok=True)
    for kind, item in plan.steps:
        if kind == "write":
            rel, src = plan.writes[item]
            dest = target / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dest)
        else:
            argv, env = item
            exe = shutil.which(argv[0]) or argv[0]  # Windows needs the full path to .cmd shims
            print(f"$ {' '.join(argv)}", flush=True)
            done = subprocess.run([exe, *argv[1:]], cwd=target, env={**os.environ, **env})
            if done.returncode != 0:
                raise InstallError(f"'{' '.join(argv)}' exited with {done.returncode}")


# ---------- command line ----------


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description="Install a spec-driven development methodology into a repo.")
    parser.add_argument("method", nargs="?", help="methodology id (see --list)")
    parser.add_argument("target", nargs="?", help="repository folder to set up (created if missing)")
    parser.add_argument("--agent", choices=sorted(AGENT_PATHS), default="claude")
    parser.add_argument("--dry-run", action="store_true", help="print the plan and change nothing")
    parser.add_argument("--force", action="store_true", help="overwrite files that already exist")
    parser.add_argument("--list", action="store_true", help="list the methodologies and exit")
    parser.add_argument("--methods-dir", type=Path, default=HERE, help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    methods_dir: Path = args.methods_dir

    if args.list or not args.method:
        for mid in available(methods_dir):
            meta = yaml.safe_load((methods_dir / mid / "meta.yaml").read_text(encoding="utf-8"))
            print(f"{mid:15} {meta.get('name', '')}  ({meta.get('upstream', {}).get('version', '')})")
        return 0 if args.list else 2
    if not args.target:
        parser.error("target folder is required")

    target = Path(args.target).resolve()
    try:
        meta = load(methods_dir, args.method)
        folder = methods_dir / args.method
        print(f"{meta['name']} — {meta['upstream']['version']} — for {args.agent} in {target}")
        if args.dry_run:
            plan = make_plan(meta, folder, args.agent, None)
            print("Plan (dry run, nothing written):")
            print("\n".join(describe(plan)))
            for m in missing_tools(plan):
                print(f"warning: missing prerequisite {m}")
            for c in conflicts(plan, target):
                print(f"warning: would overwrite {c} (needs --force)")
            return 0
        plan = Plan(tools={p["tool"]: p["install"] for p in meta["prerequisites"]})
        missing = missing_tools(plan)
        if not missing:
            with tempfile.TemporaryDirectory(prefix="sddbench-") as tmp:
                plan = make_plan(meta, folder, args.agent, Path(tmp))
                missing = missing_tools(plan)
                if not missing:
                    clash = conflicts(plan, target)
                    if clash and not args.force:
                        raise InstallError(
                            "these files already exist (use --force to overwrite):\n  " + "\n  ".join(clash)
                        )
                    print("\n".join(describe(plan)))
                    execute(plan, target)
        if missing:
            raise InstallError("missing prerequisites:\n  " + "\n  ".join(missing))
    except InstallError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"\nDone. Prompt sheet: {(folder / 'PROMPTS.md').as_posix()}")
    print(f"Next: {meta['next']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
