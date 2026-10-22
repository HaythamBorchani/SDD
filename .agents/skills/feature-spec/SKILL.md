---
name: feature-spec
description: Draft a new feature spec folder (requirements.md, plan.md, validation.md) under specs/ following this project's spec-driven workflow. Use when the user asks to spec, plan or start a new feature.
---

# Feature spec skill

Use this when the user wants to start a new feature. You produce a spec; you do NOT write code.

## Steps

1. Read `specs/mission.md`, `specs/tech-stack.md`, `specs/roadmap.md`, the latest entries of `CHANGELOG.md`
   and the most recent existing feature spec for style (if there is none yet, the one in `examples/`). Find the next `planned` phase in the roadmap,
   unless the user named a feature. Check it fits the mission's scope; if not, say so and stop.
2. Create and switch to the branch `feature/YYYY-MM-DD-<feature-name>` (today's date, short kebab-case name).
3. Ask the user, in one message, only what you cannot infer. Wait for the answers before writing any file:
   - The goal in one sentence.
   - Who uses it and what they need (user stories).
   - What is explicitly out of scope.
   - Any performance, security or other non-functional expectations.
4. Create `specs/YYYY-MM-DD-<feature-name>/` (same name as the branch) with three files, using the templates below.
5. In `requirements.md`: give every story a `US` ID, every functional requirement an `R` ID,
   every non-functional requirement an `NF` ID. Set status to **draft**.
6. In `validation.md`: give every check a `V`/`M`/`A` ID, tag it with the requirement ID(s) it covers,
   and fill the coverage table. Every R and NF ID must appear at least once.
7. Fill `plan.md` by reading the current code: real file paths, not guesses.
   Organise it as numbered task groups. Group 1 is setup; group 2 writes the tests (test-first).
   Put assumptions under "Open questions".
8. In `specs/roadmap.md`, fill in the spec folder for this phase and mark it `current`.
9. Run the `clarify-spec` skill on the new `requirements.md`, then stop. Do not implement.

## Template: requirements.md

```markdown
# <Feature> (YYYY-MM-DD): Requirements
> The WHAT and WHY. Owned by the human. Every ID must be covered in validation.md.

**Status:** draft → clarified → approved  ← _current: draft_

## Goal
## User stories            (US1, US2…)
## Data                    (fields, types, required/optional, limits, null vs missing)
## Functional requirements (table: ID R1… | Story | Requirement with exact status codes)
## Non-functional requirements (table: ID NF1… | Category | Measurable requirement)
## Out of scope (do NOT build)
## Clarifications          (table: # | Question | Answer)
```

## Template: plan.md

```markdown
# <Feature> (YYYY-MM-DD): Plan
> The HOW. Agent drafts, human approves. Requires requirements.md status approved.

**Branch:** `feature/YYYY-MM-DD-<feature-name>`

## Approach
## Files to create / change (table: File | Purpose | Requirements)
## Task groups
### 1. Setup
- [ ] 1.1 …
### 2. Tests first
- [ ] 2.1 Write tests for all V checks (named after the behaviour, no spec IDs);
      write each test's name next to its check in validation.md; confirm they fail.
### 3…n. Implementation groups, small and ordered; each task lists the IDs it satisfies.
### n+1. Finish
- [ ] Lint + architecture checks; run validation.md and report.
- [ ] Update CHANGELOG.md (changelog skill); open PR (do not merge).
## Decisions
## Open questions
```

## Template: validation.md

```markdown
# <Feature> (YYYY-MM-DD): Validation
> How we know it's DONE. Tests are written first.

## Automated tests (V01… each tagged with the R/NF/C IDs it covers and, once written, the test(s) implementing it — test names describe behaviour, never the ID)
## Coverage (table: Requirement | Checks — every ID appears)
## Commands that must pass
## Manual check (M01…)
## Architecture check against tech-stack.md (A01…)
## Report format
```

## Quality bar

- Every requirement is testable: concrete input and expected output, numbers instead of adjectives.
- Every requirement ID has at least one validation check; every check names its IDs.
- IDs stay in the spec files. Nothing in the plan asks for IDs in code, comments or test names.
- Task groups are small enough to finish, commit and verify one at a time.
