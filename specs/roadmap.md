# Roadmap

> **TEMPLATE — not filled in yet.** Run the `constitution` skill to replace every `<…>` placeholder.
> A filled-in example is in `examples/recipe-box/specs/roadmap.md`.

> Part of the project constitution (with `mission.md` and `tech-stack.md`).
> The WHEN: features in order. Only one feature is "current" at a time.
> Revisited after every feature (see Replanning below).

## Phase 1 — <name> (MVP)

Each row is one small phase of work: one branch, one spec folder, one merge.
Spec folders are named `YYYY-MM-DD-<feature-name>` (the date the spec was started).

| Order | Feature    | Status  | Spec folder |
|-------|------------|---------|-------------|
| 1.1   | <Feature>  | planned | —           |
| 1.2   | <Feature>  | planned | —           |

**MVP is done when** <a user can … , with every feature tested>.

## Phase 2 — <name>

| Order | Feature    | Status | Notes |
|-------|------------|--------|-------|
| 2.1   | <Feature>  | idea   |       |

## Backlog / parking lot

Ideas that are NOT planned. Moving one into a phase needs a change to `mission.md` scope first.
Ideas that need research get a dated note in `backlog/`.

- <Idea>

## Replanning (after every feature)

- [ ] `CHANGELOG.md` updated on the feature branch (`changelog` skill) and included in the PR.
- [ ] Feature PR reviewed and merged into `main`; feature branch deleted.
- [ ] Mark the finished feature `done` and the next one `current`.
- [ ] Did implementation reveal a rule for `tech-stack.md`? Add it.
- [ ] Does `mission.md` still describe what we're building? Adjust scope if needed.
- [ ] Did the shipped code differ from its spec? Update the spec to match reality.
- [ ] Are the next features still in the right order and still needed?
- [ ] Draft the next feature spec folder (`feature-spec` skill), then run `clarify-spec` on it. Don't implement yet.
