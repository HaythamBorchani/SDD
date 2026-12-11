# Anthropic best-practices workflow: prompt sheet

Interview → SPEC.md → build in a fresh session → subagent review.
Dossier: [docs/methodologies/anthropic.md](../../docs/methodologies/anthropic.md).

```bash
python methodologies/instantiate.py anthropic <your-repo> [--agent opencode]
```

Installs a rules file with a project-facts block and three commands (`/interview`, `/build`, `/review`).

## 1. Interview

> /interview Tasks get an optional due date; `todo list --overdue` shows late tasks.

Without the command: *"Interview me in detail until you could write the spec, then write it to SPEC.md."*
**Produces** questions. **You check**: answer them; pick "recommended" when you have no opinion.

## 2. Write SPEC.md

Happens at the end of the interview. **Produces** `SPEC.md` (requirements, edge cases, out of scope, done when).
**You check**: read it and correct anything wrong before building.

## 3. Build in a fresh session

Start a new session (`/clear` or a new chat), then:

> /build

**Produces** code and tests. **You check** the reported test output.

## 4. Subagent review

> /review

**Produces** findings and fixes. **You check** the final diff.
