# Tech Stack

> **TEMPLATE — not filled in yet.** Run the `constitution` skill to replace every `<…>` placeholder.
> The "Testing rules" and "Git workflow" sections are stack-neutral defaults: keep them unless you decide otherwise.
> A filled-in example is in `examples/recipe-box/specs/tech-stack.md`.

> Part of the project constitution (with `mission.md` and `roadmap.md`).
> The HOW for the whole project: technologies, structure, rules every feature follows.
> Change only deliberately, in its own commit, with the reason in the message.

## Technologies

| Concern         | Choice        | Version   | Why                     |
|-----------------|---------------|-----------|-------------------------|
| Language        | <…>           | <…>       | <one-line reason>       |
| Framework       | <…>           | <…>       | <…>                     |
| Database        | <…>           | <…>       | <…>                     |
| Migrations      | <…>           | <…>       | <…>                     |
| Tests           | <…>           | <…>       | <…>                     |
| Lint / format   | <…>           | <…>       | <…>                     |
| Dependencies    | <…>           | <…>       | <…>                     |

No other runtime dependency may be added without asking first and explaining why.

## Repository layout

```
<project>/
├── AGENTS.md              ← entry point for agents (points to specs/)
├── CHANGELOG.md           ← what shipped, by date (updated before every merge)
├── prompts.md             ← cheat sheet of prompts for each step of the workflow
├── CLAUDE.md              ← Claude Code entry point: imports AGENTS.md and the constitution
├── opencode.json          ← auto-loads the constitution into every OpenCode session
├── .claude/
│   ├── skills/            ← reusable workflow skills (read by Claude Code and OpenCode)
│   ├── settings.json      ← Claude Code permissions and hooks that enforce AGENTS.md boundaries
│   └── hooks/             ← hook scripts
├── backlog/               ← dated research notes, not scheduled
├── <source folder>/       ← <what lives where>
├── <migrations folder>/   ← committed migrations are never edited
├── <tests folder>/
└── specs/
    ├── mission.md
    ├── tech-stack.md      ← this file
    ├── roadmap.md
    └── YYYY-MM-DD-<feature-name>/   ← plan.md, requirements.md, validation.md
```

## Architecture rules

1. <Rule an agent can check in a code review, e.g. "No SQL outside the data-access layer".>
2. <…>

## Coding conventions

- <Naming, typing, formatting and error-handling rules.>
- No commented-out code, no debug prints (use the logger).

## Testing rules

- **Test-first.** Write the tests for a feature's `validation.md` checks before the implementation,
  run them, and confirm they fail for the right reason. Then implement until they pass.
- Test names start with the check ID they cover (e.g. `v07_list_empty`).
- <Minimum tests per endpoint / component, test database setup.>
- `<test command>` must pass before a feature is done.
- Never delete or weaken an existing test to make a change pass. If a test seems wrong, say so and stop.

## Git workflow

- `main` is always green (all tests pass). Nobody commits to it directly.
- One branch per roadmap phase: `feature/YYYY-MM-DD-<feature-name>` (same name as the spec folder).
- Commit after each task group in `plan.md`. Conventional Commits with the feature name as scope:
  `feat(<feature>): …`, `test(<feature>): …`, `docs(<feature>): …`.
- Spec files are committed in the same branch as the code they describe.
  A change to `requirements.md` gets its own commit with the reason in the message.
- One pull request per feature. The PR description links the spec folder and pastes the validation report.
- The agent opens the PR but never merges it; the human reviews and merges.
- `CHANGELOG.md` is updated on the feature branch before merging (`changelog` skill).

## Commands

```bash
<install command>
<run locally>
<run tests>
<lint>
<create / apply a migration>
```
