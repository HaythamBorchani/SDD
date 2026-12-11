# BMAD Method v7: prompt sheet

For one self-contained change use `/bmad-build`. For connected work, plan an epic with the product owner
(Sofia) first. Dossier: [docs/methodologies/bmad.md](../../docs/methodologies/bmad.md).

```bash
python methodologies/instantiate.py bmad <your-repo> [--agent opencode]
```

Runs `npx skills add` for BMAD's `core-tools` and `method` skill sets at `v7.2.1` (needs Node 22+, uv, git).
BMAD has no SPDX licence, so SDD Bench never copies its files: its installer fetches them.

## 1. Setup (once)

> /bmad setup

**Produces** `_bmad/`. **You check**: commit it. On existing code, keep a short verified `AGENTS.md`.

## 2. Clarify (optional)

> Mary, help me clarify this idea: tasks get an optional due date and an overdue list.

## 3. Plan the tree (epic-sized work)

> /bmad-agent-po Plan an epic for due dates and overdue listing, with refined stories.

**Produces** epics and stories in `tickets.toml`. **You check**: approve the breakdown.

## 4. Build

> /bmad-build Add an optional --due date to `todo add`.

One fresh chat per skill; `/bmad-build-auto` runs unattended. **You check**: answer intent-gap questions and
approve the plan on the full route.

## 5. Review

The review step runs inside `bmad-build`. **You check** each build's findings.

## 6. Mark done

Mark the story done yourself.

## 7. Retrospective

> Run a retrospective on this epic.
