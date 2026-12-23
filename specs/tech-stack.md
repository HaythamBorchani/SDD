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
| Harness         | Harbor                         | 0.28.x  | Task format, containers, hidden-test verifier, multi-step chains, parallel runs (decision: `docs/decisions/2026-12-11-harness.md`) |
| Isolation       | Docker Desktop (Linux containers) | 24+  | Harbor's local runtime; every run in a fresh container       |
| Agent           | Claude Code, pinned version    | pinned  | The fixed agent under test                                   |
| Agent driver    | Claude Code CLI headless (`claude -p`, owner's plan) or Claude Agent SDK (Python, API key) | pinned | Runs methodology phases (fresh or resumed sessions) and answers gates programmatically; backend choice in `docs/decisions/2026-12-11-agent-billing.md` |
| Dev workflow    | OpenSpec CLI                   | 2.3.0   | Develops this repo (not a runtime dependency); see `AGENTS.md` |
| Results store   | JSONL (raw) + SQLite (stdlib)  | —       | Append-only raw records; SQL for aggregation                 |
| Reports         | Jinja2 → Markdown/HTML         | 3.x     | Static, diffable reports with no server                      |
| Tests           | pytest                         | 8.x     | Harness tests; tasks' hidden suites are pytest too where possible |
| Lint / format   | ruff (lint + format), mypy     | latest  | One fast linter/formatter, static types                      |

Another runtime dependency may be added only with its reason recorded in the change's `design.md` and in this table.
Packages needed only by a task's starting repo live in that task, not in the harness.

## Repository layout

```
SDD/
├── AGENTS.md              ← entry point for agents: autonomous OpenSpec workflow
├── CLAUDE.md              ← imports AGENTS.md and the constitution for Claude Code
├── CHANGELOG.md           ← what shipped, by date (updated before every merge)
├── prompts.md             ← cheat sheet of prompts for the workflow
├── opencode.json          ← auto-loads the constitution into every OpenCode session
├── .agents/skills/        ← skills for developing THIS repo (OpenSpec + constitution + changelog), mirrored in .claude/skills/
├── openspec/              ← config.yaml, living specs/ and changes/ (archive/ holds finished changes)
├── backlog/               ← dated research notes, e.g. on candidate methodologies
├── examples/              ← sample specs from the course; never edited
├── docs/                  ← documents for the owner; docs/index.html is the review hub
│   ├── decisions/         ← dated decision records
│   ├── research/          ← literature reviews that feed the roadmap (methodologies, evaluation)
│   ├── methodologies/     ← one dossier per benchmarked methodology (how to run it)
│   ├── harness/           ← benchmark harness options and the choice made
│   └── protocol.md        ← the evaluation protocol every benchmark follows
├── methodologies/         ← installable templates; README.md lists them
│   ├── instantiate.py     ← installs a method into any repo (stdlib + PyYAML; wrapped by the CLI from 2.1)
│   └── <name>/            ← one methodology each
│       ├── meta.yaml      ← upstream source, pin, licence, prerequisites, install steps, phases with prompts and gates
│       ├── PROMPTS.md     ← copy-paste prompt for each phase
│       └── template/      ← authored files only; upstream files are fetched at the pinned ref, never vendored
├── tasks/<name>/          ← one benchmark task each, in Harbor task format
│   ├── task.toml          ← timeouts, resources, network, metadata
│   ├── instruction.md     ← the visible brief the agent sees
│   ├── environment/       ← Dockerfile (+ starter repo for brownfield tasks)
│   ├── tests/             ← hidden acceptance tests; Harbor uploads them only after the agent finishes
│   ├── steps/step-N/      ← change requests of a chain (instruction + tests per step)
│   └── stakeholder/       ← hidden detailed brief for the simulated stakeholder; never in the container
├── src/sddbench/          ← the harness package
│   ├── cli.py             ← Typer entry point
│   ├── schemas/           ← Pydantic schemas for methodology and task folders (`sddbench validate`)
│   ├── harbor_agent.py    ← custom Harbor agent: installs the methodology template, starts the driver
│   ├── driver/            ← runs a methodology's headless steps through Claude Code (`claude -p`; Agent SDK backend later), routes gates to the stakeholder
│   ├── stakeholder/       ← simulated human service (runs outside the container) answering from the hidden brief
│   ├── metrics/           ← scoring from a finished workspace + transcript
│   └── report/            ← aggregation and report rendering
├── tests/                 ← harness tests (pytest)
├── results/               ← run outputs; git-ignored except published reports
└── specs/                 ← the constitution
    ├── mission.md
    ├── tech-stack.md      ← this file
    └── roadmap.md
```

## Architecture rules

1. **Data, not code, defines benchmarks.** Methodologies and tasks are folders validated against Pydantic schemas;
   adding one never needs a change in `src/`.
2. **Hidden stays hidden.** Neither `tasks/*/tests/` nor `tasks/*/stakeholder/` is present in an agent workspace during the run.
   Scoring runs in a separate step after the agent has finished.
3. **One place talks to the agent.** Only `src/sddbench/driver/` calls Claude Code (`claude -p` or the Agent SDK);
   it reads each methodology's phases and gates from its `meta.yaml`, never from code.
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
- Shell scripts and Dockerfiles keep LF line endings (`.gitattributes`); they run in Linux containers.
- **No spec references in code.** Code, comments, docstrings, test names, test markers/tags and log messages
  never mention requirement or check IDs (`R3`, `NF1`, `V07`…), spec folder paths or roadmap phases.
  Comments explain *why* in plain words. The link between specs and code lives in `openspec/`
  (proposals, delta specs, tasks), commit messages and PR descriptions only.
- **Concise comments.** Comment only what the code can't say itself: a reason, a constraint, a workaround.
  One line where possible; never restate what the code does or narrate the change ("added X", "now uses Y").
  Docstrings: one summary line, plus parameters, return value or errors only when names and types don't make them obvious.

## Testing rules

- **Test-first.** Each task group starts with tests for the scenarios in the change's delta specs:
  write them, run them, confirm they fail for the right reason, then implement until they pass.
- Test names describe the behaviour they check (e.g. `list_returns_empty_when_there_are_no_items`), never a spec ID.
- Harness tests never call a real agent or paid API: use the fake adapter and recorded transcripts in `tests/fixtures/`.
  Tests that need Docker are marked `docker` and skipped when it is unavailable.
- Every methodology and task folder is checked by a schema test (it loads and validates).
- `uv run pytest` must pass before a change is archived.
- Never delete or weaken an existing test to make a change pass. If a test seems wrong, record it in the change's `design.md`.

## Git workflow

- `main` is always green (all tests pass). Nobody commits to it directly.
- One branch per OpenSpec change: `change/<change-id>`; documentation-only rows use `docs/<topic>`.
- Commit after each task group. Conventional Commits: `feat: …`, `test: …`, `docs: …`, `chore: …`.
- Spec artifacts (`openspec/changes/<id>/`) are committed in the same branch as the code they describe.
- One pull request per change. The agent pushes and opens it; the owner merges or tells the agent to merge.
- `CHANGELOG.md` is updated on the branch before the pull request (`changelog` skill).

## Commands

```bash
uv sync                                   # install
openspec validate --all --strict          # check change and spec formats
uv run sddbench validate                  # check every methodology and task folder
uv run sddbench run --methodology <m> --task <t> --reps 3 --live   # spends money
uv run sddbench report                    # build the comparison report from results/
uv run pytest                             # tests
uv run ruff check . && uv run ruff format --check . && uv run mypy src
```

No database migrations: SQLite is rebuilt from the JSONL records whenever it is needed.
