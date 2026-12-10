# Tech Stack

> Part of the project constitution (with `mission.md` and `roadmap.md`).
> The HOW for the whole project: technologies, structure, rules every feature follows.
> Change only deliberately, in its own commit, with the reason in the message.

## Technologies

| Concern         | Choice                         | Version | Why                                                          |
|-----------------|--------------------------------|---------|--------------------------------------------------------------|
| Language        | Python                         | 3.12    | Scripting, subprocess control, data analysis in one language |
| Packaging / env | uv                             | latest  | Fast, lockfile-based, one tool for env, deps and running     |
| CLI             | Typer                          | 0.x     | Typed CLI with little boilerplate                            |
| Config / models | Pydantic + PyYAML              | 2.x / 6.x | Validated `meta.yaml`, `task.yaml` and run records         |
| Isolation       | Docker (via `docker` CLI)      | 24+     | Each run gets a fresh, throwaway workspace and toolchain     |
| Agent (first)   | Claude Code headless (`claude -p`) | latest | Scriptable, JSON output with token and cost usage       |
| Results store   | JSONL (raw) + SQLite (stdlib)  | —       | Append-only raw records; SQL for aggregation                 |
| Reports         | Jinja2 → Markdown/HTML         | 3.x     | Static, diffable reports with no server                      |
| Tests           | pytest                         | 8.x     | Harness tests; tasks' hidden suites are pytest too where possible |
| Lint / format   | ruff (lint + format), mypy     | latest  | One fast linter/formatter, static types                      |

No other runtime dependency may be added without asking first and explaining why.
Packages needed only by a task's starting repo live in that task, not in the harness.

## Repository layout

```
SDD/
├── AGENTS.md              ← entry point for agents (points to specs/)
├── CHANGELOG.md           ← what shipped, by date (updated before every merge)
├── prompts.md             ← cheat sheet of prompts for each step of the workflow
├── opencode.json          ← auto-loads the constitution into every OpenCode session
├── .agents/skills/        ← skills for developing THIS repo (not a benchmarked methodology)
├── backlog/               ← dated research notes, e.g. on candidate methodologies
├── examples/              ← sample specs from the course; never edited
├── docs/                  ← presentations about the methodology
│   ├── research/          ← literature reviews that feed the roadmap (methodologies, evaluation)
│   ├── methodologies/     ← one dossier per benchmarked methodology (how to run it)
│   ├── harness/           ← benchmark harness options and the choice made
│   └── protocol.md        ← the evaluation protocol every benchmark follows
├── methodologies/<name>/  ← one benchmarked methodology each
│   ├── meta.yaml          ← upstream source, version/commit, date checked, workflow steps, adaptations
│   └── template/          ← files copied into the run workspace (AGENTS.md, skills, spec templates, …)
├── tasks/<name>/          ← one benchmark task each
│   ├── task.yaml          ← metadata, budget, features in order
│   ├── brief.md           ← what the agent sees
│   ├── hidden/            ← detailed brief + acceptance tests; never mounted into the agent's workspace
│   └── starter/           ← optional starting repo (brownfield tasks)
├── src/sddbench/          ← the harness package
│   ├── cli.py             ← Typer entry point
│   ├── agents/            ← one adapter per coding agent
│   ├── runner/            ← workspace setup, run loop, isolation
│   ├── stakeholder/       ← simulated human for questions and approvals
│   ├── metrics/           ← scoring from a finished workspace + transcript
│   └── report/            ← aggregation and report rendering
├── tests/                 ← harness tests (pytest)
├── results/               ← run outputs; git-ignored except published reports
└── specs/
    ├── mission.md
    ├── tech-stack.md      ← this file
    ├── roadmap.md
    └── YYYY-MM-DD-<feature-name>/   ← plan.md, requirements.md, validation.md
```

## Architecture rules

1. **Data, not code, defines benchmarks.** Methodologies and tasks are folders validated against Pydantic schemas;
   adding one never needs a change in `src/`.
2. **Hidden stays hidden.** Nothing under `tasks/*/hidden/` is copied or mounted into an agent workspace.
   Scoring runs in a separate step after the agent has finished.
3. **Agents behind one interface.** Only code in `src/sddbench/agents/` calls an agent CLI or API.
   The runner talks to an `AgentAdapter` protocol.
4. **Every run is a record.** A run writes one JSON record (inputs, versions, seed, metrics, paths to transcript
   and workspace archive) to `results/`. Reports are computed from records only, never from live state.
5. **Runs are isolated.** Each run gets a fresh workspace in its own container, with a time and cost budget
   enforced by the runner. A run that exceeds its budget is recorded as failed, not dropped.
6. **Paid calls are opt-in.** Any command that spends API money needs an explicit flag (e.g. `--live`) and prints
   an estimated cost first. Tests use a fake agent adapter.

## Coding conventions

- Type hints everywhere; `mypy --strict` clean on `src/`. Pydantic models for anything read from disk.
- Errors: raise specific exceptions inside the package; the CLI turns them into one-line messages and a non-zero exit code.
- Logging through the `logging` module; no `print` outside the CLI output layer.
- No commented-out code, no debug prints (use the logger).
- **No spec references in code.** Code, comments, docstrings, test names, test markers/tags and log messages
  never mention requirement or check IDs (`R3`, `NF1`, `V07`…), spec folder paths or roadmap phases.
  Comments explain *why* in plain words. The link between specs and code lives in `specs/`
  (`plan.md`, `validation.md`), commit messages and PR descriptions only.
- **Concise comments.** Comment only what the code can't say itself: a reason, a constraint, a workaround.
  One line where possible; never restate what the code does or narrate the change ("added X", "now uses Y").
  Docstrings: one summary line, plus parameters, return value or errors only when names and types don't make them obvious.

## Testing rules

- **Test-first.** Write the tests for a feature's `validation.md` checks before the implementation,
  run them, and confirm they fail for the right reason. Then implement until they pass.
- Test names describe the behaviour they check (e.g. `list_returns_empty_when_there_are_no_items`), never a spec ID.
  Each check in `validation.md` names the test(s) that cover it; rename a test → update `validation.md` in the same commit.
- Harness tests never call a real agent or paid API: use the fake adapter and recorded transcripts in `tests/fixtures/`.
  Tests that need Docker are marked `docker` and skipped when it is unavailable.
- Every methodology and task folder is checked by a schema test (it loads and validates).
- `uv run pytest` must pass before a feature is done.
- Never delete or weaken an existing test to make a change pass. If a test seems wrong, say so and stop.

## Git workflow

- `main` is always green (all tests pass). Nobody commits to it directly.
- One branch per roadmap phase: `feature/YYYY-MM-DD-<feature-name>` (same name as the spec folder).
- Commit after each task group in `plan.md`. Conventional Commits with the feature name as scope:
  `feat(<feature>): …`, `test(<feature>): …`, `docs(<feature>): …`.
- Spec files are committed in the same branch as the code they describe.
  A change to `requirements.md` gets its own commit with the reason in the message.
- One pull request per feature. The PR description links the spec folder and pastes the validation report.
- The agent opens the PR but never merges it; the human reviews and merges.
- `CHANGELOG.md` is updated on the feature branch before merging (`changelog` skill).

## Commands

```bash
uv sync                                   # install
uv run sddbench validate                  # check every methodology and task folder
uv run sddbench run --methodology <m> --task <t> --reps 3 --live   # spends money
uv run sddbench report                    # build the comparison report from results/
uv run pytest                             # tests
uv run ruff check . && uv run ruff format --check . && uv run mypy src
```

No database migrations: SQLite is rebuilt from the JSONL records whenever it is needed.
