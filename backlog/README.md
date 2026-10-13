# Backlog — research notes

Notes the agent or a human writes while exploring options that are **not scheduled yet**:
comparisons, spikes, "how would we do X" answers. Kept here so the research isn't lost and
doesn't clutter `specs/`.

## Rules

- One note per topic, named `YYYY-MM-DD-<topic>.md` (the date the research was done).
- A note is input, not a plan: never implement from it directly. To build something from it,
  add a row to `specs/roadmap.md`, then scaffold the feature with the `feature-spec` skill.
- One-line ideas go in "Backlog / parking lot" in `specs/roadmap.md`. Use this folder when an
  idea needs more than a line (options, trade-offs, a recommendation).
- Notes are not updated to match later decisions. If a decision changes, write a new dated note.

## Note template

```markdown
# <Topic>

**Context:** the question being answered and the constraints that matter.

## Options

### 1. <Option> (Recommended)
- Pros / cons, cost, local developer experience, caveats.

### 2. <Option>
- ...

## Recommendation

What to choose and why, in two or three sentences. Which roadmap feature it would affect.
