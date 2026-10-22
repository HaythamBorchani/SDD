---
name: constitution
description: Create or update the project constitution (specs/mission.md, specs/tech-stack.md, specs/roadmap.md) by interviewing the user for a new project, or by documenting an existing codebase. Use when starting spec-driven development on any repo.
---

# Constitution skill

The constitution is the project-level layer of spec-driven development:
`mission.md` (why), `tech-stack.md` (how), `roadmap.md` (when).
You draft it; the human edits and approves it. Do not write application code.

If the files in `specs/` still contain the **TEMPLATE** banner and `<…>` placeholders, replace them
completely: keep the section structure, and keep the stack-neutral "Testing rules", "Git workflow"
and "Replanning" sections unless the user wants different rules. Remove the TEMPLATE banner.
`examples/` shows what finished files look like; never copy its project content.

First, decide the mode:
- **New project:** the repo has no application code yet → follow "Mode A".
- **Existing codebase:** the repo already has code → follow "Mode B".
Tell the user which mode you picked and why.

## Mode A — new project (interview)

1. Ask the user these questions in one message (skip any already answered):
   - What are you building, in one or two sentences? Who is it for?
   - What problem does it solve for them?
   - What is explicitly out of scope?
   - Which language, framework, database and hosting do you want (or should I propose)?
   - What does the MVP need to do? What comes after?
   - Any hard rules (security, compliance, performance, style)?
2. Draft the three files with the structure below.
3. Put every assumption you made in a final "Assumptions to confirm" list in your reply.
4. Stop and ask the user to review and edit.

## Mode B — existing codebase (document what is there)

1. Explore before asking anything: README, dependency files (`pyproject.toml`, `package.json`, …),
   folder structure, entry points, tests, CI config, linters, recent `git log`.
2. Draft `tech-stack.md` from what the code **actually does**, not from what would be ideal:
   - Technologies and versions found in dependency files.
   - The real folder layout and where each kind of code lives.
   - Architecture patterns you can see repeated (cite 1–2 example files per pattern).
   - Inconsistencies: list them under "Known deviations" instead of hiding them.
   - Spec references in code (requirement/check IDs or spec paths in comments, docstrings or test names):
     keep the "No spec references in code" rule and list the offending files under "Known deviations".
     Cleaning them up is its own task (prompts.md, "Remove spec references from existing code").
   - The real commands for install, run, test, lint (verify they run, if possible).
3. Draft `mission.md` from the README and code; mark every guess with `(?)`.
4. Draft `roadmap.md` with a "Phase 0 — Current state" table listing existing features as `done`,
   then ask the user for the next features.
5. If there is no `CHANGELOG.md` in the project root, run the `changelog` skill to backfill it from git history.
   Then add a bullet under today's date: "Documented the existing codebase as a spec-driven constitution."
6. Ask the user to confirm the `(?)` items and decide which "Known deviations" become rules to enforce
   for new code, and which are left as they are.
7. Stop. Do not refactor existing code to match the new rules unless a feature spec asks for it.

## File structure

**mission.md:** What we are building · Who it is for · Problems we solve ·
Principles (used to settle ambiguous specs) · In scope · Out of scope · Success looks like.

**tech-stack.md:** Technologies (table with a "Why" column) · Repository layout ·
Architecture rules · Coding conventions · Testing rules (test-first) · Git workflow · Commands.

**roadmap.md:** Phases with feature tables (#, feature, status, spec folder) ·
MVP definition · Backlog / parking lot · Replanning checklist.

## Quality bar

- Every rule is concrete enough that an agent can check it in a code review.
- No aspirational rules the codebase cannot follow today (put those in the roadmap as features).
- Each file fits on about two screens; move detail into feature specs.
