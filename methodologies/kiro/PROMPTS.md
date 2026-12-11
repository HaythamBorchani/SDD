# Kiro spec workflow: prompt sheet

Reproduction of Kiro's spec workflow for Claude Code or OpenCode. Dossier: [docs/methodologies/kiro.md](../../docs/methodologies/kiro.md).

```bash
python methodologies/instantiate.py kiro <your-repo> [--agent opencode]
```

Installs `CLAUDE.md` (or `AGENTS.md`), `.kiro/steering/`, `.kiro/templates/` and seven commands.
Ready-made alternative with extra steps: `npx cc-sdd@3.1.0` (gotalab/cc-sdd).

## 1. Steering (once per project)

> Fill in .kiro/steering/product.md, tech.md and structure.md from this repository. Ask me only what the code
> cannot tell you. Keep each file under one screen.

**Produces** three steering files, loaded into every session. **You check** that they are true and short.

## 2. Requirements

> /spec-requirements due-dates Tasks get an optional due date; `todo list --overdue` shows late tasks.

**Produces** `.kiro/specs/<feature>/requirements.md`. **You check** that every criterion is one testable EARS rule.
Reply with corrections until it is right, then approve.

## 3. Analyze requirements (optional)

> /analyze-requirements due-dates

**Produces** up to five questions citing criterion ids. **You check** and answer; it updates the file.

## 4. Design

> /spec-design due-dates

**Produces** `design.md`. **You check** feasibility, data models, error handling, and that every criterion is covered.

## 5. Tasks

> /spec-tasks due-dates

**Produces** `tasks.md`, each task citing `_Requirements: X.Y_`. **You check** that no criterion is left uncited.

## 6. Execute (one task at a time)

> /spec-execute due-dates 1.1

**Produces** code for one task, test output and a ticked box. **You check** the diff before the next task.

## 7. Sync (when a spec changes)

> I changed requirement 2 in requirements.md. /spec-sync due-dates

**Produces** updated design and tasks. **You check** the list of changes.

## Small changes and bugs

> /quick-spec Fix: `todo list --overdue` shows tasks due today.
