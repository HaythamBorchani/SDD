# CLAUDE.md

Claude Code entry point. The workflow, file map and boundaries live in `AGENTS.md`, shared with
other agents (OpenCode reads it directly). Keep project rules there or in `specs/`, not here.

@AGENTS.md

## Constitution (loaded in every session)

@specs/mission.md
@specs/tech-stack.md
@specs/roadmap.md

## Claude Code specifics

- Skills live in `.claude/skills/` and can be run as `/constitution`, `/feature-spec`, `/clarify-spec`, `/changelog`.
- When a skill says to ask the user, use the AskUserQuestion tool for questions with a few likely
  answers (put the suggested default first, marked "(Recommended)"; at most 4 questions per call).
  Ask open-ended questions as plain text in one message. Wait for the answers before writing any file.
- A feature's `plan.md` lives in `specs/YYYY-MM-DD-<feature-name>/`. Plan mode's own plan is not a
  substitute for it: when a plan is approved in plan mode, write it into the feature's `plan.md`.
- `.claude/settings.json` enforces some boundaries (no merging PRs, no pushing or committing to `main`,
  no edits to `examples/`, a prompt before editing the constitution, `requirements.md` or `CHANGELOG.md`).
  If a call is blocked, do not look for a workaround: tell the user.
