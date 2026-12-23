# Proposal

## Why

Roadmap 2.1b (proposed in the 1.6 decision, accepted by the owner on 2026-12-23). The owner wants to start
benchmarking on their Claude Code subscription now, but the protocol-grade harness (Docker, Harbor, simulated
stakeholder, rows 2.1–2.6) is weeks away. A small local runner gives a first end-to-end run within days. It
checks that the arms run headless, measures tokens and plan usage per episode, and finds problems early. Its
results are a smoke test, not evidence.

## What Changes

- New `sddbench` Python package with a Typer CLI and a `pilot` command group:
  - `sddbench pilot run --arm <id> --task <id> [--reps N] --live`: installs the arm into a fresh temporary
    workspace outside the repository, drives its headless steps with the Claude Code CLI (`claude -p`, streamed
    JSON) on the owner's subscription token, answers every gate with one fixed reply, then scores the workspace
    with the task's hidden tests in a separate copy and writes one JSON run record per run.
  - `sddbench pilot report`: aggregates run records into a per-arm table (mean ± standard deviation, n).
- An optional `headless` section in `meta.yaml` for the three pilot arms (Spec Kit, OpenSpec, no-spec): the
  ordered prompts, which steps continue the previous session, and capped repeat loops.
- One pilot task, `tasks/todo-due-dates/`, in Harbor's folder layout: a visible brief with a fixed CLI contract,
  project facts, hidden black-box tests and a reference solution the tests are checked against.
- A fake `claude` executable for tests. No test calls the real agent.

## Capabilities

### New Capabilities
- `pilot-benchmark`: running methodology arms on pilot tasks on the host, scoring them with hidden tests, and
  reporting the results.

### Modified Capabilities

## Impact

- New: `pyproject.toml`, `src/sddbench/`, `tasks/todo-due-dates/`, `tests/` additions, `results/` (git-ignored).
- Changed: `methodologies/{spec-kit,openspec,no-spec}/meta.yaml` (new optional section only; install is unchanged).
- Dependencies: Typer, Pydantic and PyYAML, all already listed in `specs/tech-stack.md`. Nothing new.
- Owner prerequisites before a live run (roadmap 2.0): the Claude Code CLI on PATH, `claude setup-token`, and `uv`
  (Spec Kit's installer uses `uvx`).

## Out of scope

- Docker, Harbor, containers and the simulated stakeholder (rows 2.1–2.5).
- Statistical analysis beyond mean, standard deviation and n (row 2.6).
- Arms other than Spec Kit, OpenSpec and no-spec; tasks other than the one pilot task.
- The Agent SDK (`api`) backend.

## Assumptions

- **Runs on the host, as an owner-approved exception.** The project config says benchmark code runs in Linux
  containers. The owner chose the Docker-free pilot knowing it runs on their machine. Safeguards: the workspace is
  a temp folder outside the repo, hidden tests never enter it, transcripts are scanned for any access to the task
  folder (such runs are flagged as contaminated), and every live run needs `--live`.
- **Gates get one fixed reply, the same for every arm:** "Use your recommended options; I approve. Continue." It is
  sent when a step's final message asks something, at most twice per step, and each reply counts as an
  intervention. This rubber-stamp policy is the protocol's gate ablation, not its main condition.
- **The pilot task is fully specified** (a protocol "control" item). Without a stakeholder, planted ambiguity
  could not be answered fairly.
- **The pilot task is public.** The protocol keeps scored tasks in a private repo, but pilot results are not
  scored evidence, so the task can live here.
- **Python 3.11 is accepted** (`requires-python >= 3.11`). The development machine has 3.11 and no `uv` yet;
  the tech stack targets 3.12, which `uv` will provide.
- **This change creates the package skeleton** that row 2.1 will extend with schemas and the `validate` command.
- **Model `claude-opus-5-5`** passed explicitly, as the protocol fixes; cost is computed from tokens with the
  protocol's price sheet, never taken from the CLI's own figure.
