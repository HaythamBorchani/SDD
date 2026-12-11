# Matt Pocock's skills: prompt sheet

Grill → (prototype) → spec → tickets → implement each ticket with TDD → review → PR → retro.
Dossier: [docs/methodologies/pocock.md](../../docs/methodologies/pocock.md).

```bash
python methodologies/instantiate.py pocock <your-repo> [--agent opencode]
```

Fetches 15 skills from mattpocock/skills at commit `de544d8` (MIT) into `.claude/skills/` (or `.opencode/skills/`).
Upstream's own installer is `npx skills@latest add mattpocock/skills` (unpinned).

## 1. Setup (once)

> /setup-matt-pocock-skills

**Produces** `docs/agents/*` and an `## Agent skills` block in your rules file. **You check**: pick the tracker.

## 2. Grill with docs

> /grill-with-docs Tasks get an optional due date; `todo list --overdue` shows late tasks.

**Produces** shared understanding, a glossary and ADRs. **You check**: answer each round
("yes" accepts its recommendation) until both sides confirm.

## 3. Prototype (optional)

> /prototype

## 4. Spec (work that spans sessions)

> /to-spec

**Produces** a spec (issue or file). **You check** the proposed test seams.

## 5. Tickets

> /to-tickets

**Produces** `.scratch/<feature>/issues/NN-slug.md`. **You check** and iterate until the breakdown is right.

## 6. Implement (fresh session per ticket)

> /implement .scratch/due-dates/issues/01-store-due-date.md

**Produces** code, tests and commits via `/tdd`.

## 7. Code review

> /code-review

## 8. PR and retro

> /pr

> /retro
