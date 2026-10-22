# Tech Stack

> Part of the project constitution (with `mission.md` and `roadmap.md`).
> The HOW for the whole project: technologies, structure, rules every feature follows.
> Change only deliberately, in its own commit, with the reason in the message.

## Technologies

| Concern         | Choice                    | Version | Why                                   |
|-----------------|---------------------------|---------|---------------------------------------|
| Language        | Python                    | 3.12    | Readable, great typing support        |
| Web framework   | FastAPI                   | 0.11x   | Auto `/docs`, Pydantic validation     |
| Validation      | Pydantic                  | v2      | Comes with FastAPI                    |
| Database        | SQLite via SQLModel       | latest  | Zero setup, enough for one user       |
| Migrations      | Alembic                   | latest  | Versioned schema changes              |
| Tests           | pytest + httpx TestClient | latest  | Standard, fast                        |
| Lint / format   | ruff                      | latest  | One tool for both                     |
| Dependencies    | uv (`pyproject.toml`)     | latest  | Fast, reproducible installs           |

No other runtime dependency may be added without asking first and explaining why.

## Repository layout

```
recipe-box/
├── AGENTS.md              ← entry point for agents (points to specs/)
├── CHANGELOG.md           ← what shipped, by date (updated before every merge)
├── prompts.md             ← cheat sheet of prompts for each step of the workflow
├── opencode.json          ← auto-loads the constitution into every OpenCode session
├── .agents/skills/        ← reusable workflow skills (constitution, feature-spec, clarify-spec, changelog)
├── README.md
├── pyproject.toml
├── app/
│   ├── main.py            ← FastAPI app, router registration only
│   ├── config.py          ← all env-var configuration
│   ├── db.py              ← engine + session dependency
│   ├── models/            ← SQLModel table models
│   ├── schemas/           ← Pydantic request/response models
│   ├── routers/           ← one file per resource
│   └── services/          ← business logic, no HTTP concerns
├── migrations/            ← Alembic
├── tests/
└── specs/
    ├── mission.md
    ├── tech-stack.md      ← this file
    ├── roadmap.md
    └── YYYY-MM-DD-<feature-name>/   ← plan.md, requirements.md, validation.md
```

## Architecture rules

1. Routers handle HTTP only: parse input, call a service, return a schema. No SQL in routers.
2. Services hold business logic and receive a `Session` argument. They never import FastAPI.
3. Table models are never returned from endpoints; always map to a schema in `app/schemas`.
4. All database changes go through an Alembic migration. `create_all()` only in tests.
5. Configuration is read from environment variables in `app/config.py` only.

## Coding conventions

- Type hints on every function signature; `ruff check` and `ruff format` must pass.
- `snake_case` functions/variables, `PascalCase` classes, plural resource URLs (`/recipes`).
- `HTTPException` only in routers; services raise domain errors from `app/services/errors.py`.
- Timestamps in responses: ISO 8601, UTC.
- No commented-out code, no `print()` (use `logging`).
- No spec references in code: no requirement or check IDs (`R3`, `V07`…) or spec paths in code, comments,
  docstrings, test names or pytest markers. Comments explain *why* in plain words.
- Concise comments: one line, only for a reason, constraint or workaround the code can't show; never restate the code.
  Docstrings: one summary line; `Args:`/`Raises:` only when the type hints don't make them obvious.

## Testing rules

- **Test-first.** Write the tests for a feature's `validation.md` checks before the implementation,
  run them, and confirm they fail for the right reason. Then implement until they pass.
- Test names describe the behaviour they check (`test_list_on_empty_db_returns_no_items`), never a spec ID.
  Each check in `validation.md` names the test(s) that cover it; rename a test → update `validation.md` in the same commit.
- Each endpoint: at least one happy-path, one validation-error and one not-found test.
- Tests use in-memory SQLite set up in `tests/conftest.py`.
- `uv run pytest` must pass before a feature is done.
- Never delete or weaken an existing test to make a change pass. If a test seems wrong, say so and stop.

## Git workflow

- `main` is always green (all tests pass). Nobody commits to it directly.
- One branch per roadmap phase: `feature/YYYY-MM-DD-<feature-name>` (same name as the spec folder).
- Commit after each task group in `plan.md`. Conventional Commits with the feature name as scope:
  `feat(recipe-crud): add create endpoint`, `test(recipe-crud): add V01–V21`, `docs(recipe-crud): update plan`.
- Spec files are committed in the same branch as the code they describe.
  A change to `requirements.md` gets its own commit with the reason in the message.
- One pull request per feature. The PR description links the spec folder and pastes the validation report.
- The agent opens the PR but never merges it; the human reviews and merges.
- `CHANGELOG.md` is updated on the feature branch before merging (`changelog` skill).

## Commands

```bash
uv sync                                              # install
uv run fastapi dev app/main.py                       # run locally
uv run pytest                                        # tests
uv run ruff check . && uv run ruff format --check .  # lint
uv run alembic revision --autogenerate -m "msg"      # new migration
uv run alembic upgrade head                          # apply migrations
```
