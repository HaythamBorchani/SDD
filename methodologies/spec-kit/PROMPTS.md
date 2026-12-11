# GitHub Spec Kit: prompt sheet

Constitution once, then for each feature: specify → clarify → plan → (checklist) → tasks → analyze → implement → converge.
Dossier: [docs/methodologies/spec-kit.md](../../docs/methodologies/spec-kit.md).

```bash
python methodologies/instantiate.py spec-kit <your-repo> [--agent opencode]
```

Runs `specify init` from `github/spec-kit@v1.5.0` through `uvx` (needs [uv](https://docs.astral.sh/uv/)).
It creates `.specify/` and the `speckit-*` skills.

## 1. Constitution (once)

> /speckit-constitution Tests first for every change; simplest design that passes; no new dependency without a
> reason; every command has a --help example; errors exit non-zero with a clear message.

**Produces** `.specify/memory/constitution.md`. **You check**: 5–9 declarative, testable principles.

## 2. Specify

> /speckit-specify Users can give a task an optional due date and list overdue tasks, so they see what is late.

What and why only, no stack. **Produces** `specs/NNN-name/spec.md`. **You check**: answer the Q1–Q3 tables.

## 3. Clarify

> /speckit-clarify

**You check**: answer one question at a time.

## 4. Plan

> /speckit-plan Python 3.12 CLI with Typer, SQLite storage, pytest.

**Produces** plan.md, research.md, data-model.md, contracts/, quickstart.md. **You check** the Constitution Check.

## 5. Checklist (optional)

> /speckit-checklist ux

## 6. Tasks

> /speckit-tasks

## 7. Analyze

> /speckit-analyze

Report only. **You check** and fix what it finds before implementing.

## 8. Implement

> /speckit-implement

## 9. Converge

> /speckit-converge

Repeat Implement + Converge until it reports **Converged**, then review the diff.
