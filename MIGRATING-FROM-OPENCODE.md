# Migrating from OpenCode to Claude Code

This template was first set up for OpenCode. It now targets **Claude Code** and still works with OpenCode.
The spec-driven method is the same: constitution → feature spec → clarify → approve → tests first →
implement → validate → changelog → PR. Only the wiring that connects the agent to the files changed.

This guide explains what changed and why, and how to update a project created from the old template.

## Why anything had to change

OpenCode and Claude Code read different files when a session starts:

| What the workflow needs | OpenCode (before) | Claude Code (now) |
|-------------------------|-------------------|-------------------|
| Read the workflow and boundaries | `AGENTS.md` | `CLAUDE.md`. Claude Code reads `AGENTS.md` **only if there is no `CLAUDE.md`**, so `CLAUDE.md` imports it with `@AGENTS.md`. |
| Load the constitution into every session | `opencode.json` → `"instructions"` | `@specs/mission.md`, `@specs/tech-stack.md`, `@specs/roadmap.md` imports in `CLAUDE.md` |
| Find the skills | `.agents/skills/` | `.claude/skills/`. Claude Code ignores `.agents/`. OpenCode searches `.claude/skills/` too, so one copy serves both. |
| Interview the user before writing | The phrase "ask me your questions in one message" | The **AskUserQuestion** tool (what the course uses) |
| Write specs without implementing early | The **Plan** agent (Tab): asks before each edit | **Default** permission mode: asks before each edit |
| Read-only review | — | **Plan mode** (Shift+Tab): can't change files |
| Enforce the "do NOT" list | Instructions only | Instructions, plus permission rules and a hook in `.claude/settings.json` |

Before this change, Claude Code would have read `AGENTS.md` but found none of the four skills and
not loaded the constitution.

## What changed in the template

| Change | Files |
|--------|-------|
| **Added** `CLAUDE.md`: imports `AGENTS.md` and the three constitution files, and adds a few Claude Code notes (AskUserQuestion, where `plan.md` lives, what the guardrails do). | `CLAUDE.md` |
| **Moved** the skills from `.agents/skills/` to `.claude/skills/` (`git mv`, so history is kept). Same four skills, same frontmatter. | `.claude/skills/*/SKILL.md` |
| **Adjusted** the three interviewing skills: use a question tool (AskUserQuestion in Claude Code) when the agent has one, otherwise ask in one message as before. `clarify-spec` notes the limit of 4 questions per call. | `constitution`, `feature-spec`, `clarify-spec` |
| **Added** guardrails: permission rules and a `PreToolUse` hook (details below). | `.claude/settings.json`, `.claude/hooks/block-commit-on-main.sh` |
| **Added** `.gitignore` for personal Claude Code files (`.claude/settings.local.json`, `CLAUDE.local.md`). | `.gitignore` |
| **Updated** paths and wording: skills location, how the constitution is loaded, repository layout. | `AGENTS.md`, `specs/tech-stack.md` |
| **Rewrote** the "how to run it" guide and the prompt tips for Claude Code, with a short OpenCode section. | `README.md`, `prompts.md` |
| **Kept** for OpenCode users: `opencode.json` and `AGENTS.md` as the shared source of truth. | — |
| **Not changed:** `examples/` (never edited by rule). Its `tech-stack.md` layout still shows `opencode.json` and `.agents/skills/`; that is fine, the example only shows the level of detail expected. | `examples/` |

## The guardrails

`AGENTS.md` lists things the agent must not do. Instructions are context, not enforcement, so the rules that
can be matched by a pattern are now also enforced in `.claude/settings.json`:

| Rule in `AGENTS.md` | Enforcement |
|---------------------|-------------|
| Never merge a pull request | `deny`: `gh pr merge *` (Bash and PowerShell) |
| Never commit to `main` | `PreToolUse` hook on `git commit` checks the current branch and blocks on `main`; `deny`: `git push origin main*` |
| Never edit `examples/` | `deny`: `Edit(/examples/**)` |
| Don't change the constitution or a `requirements.md` unless asked; never rewrite `CHANGELOG.md` entries | `ask`: Claude must get your approval for every edit to `specs/mission.md`, `specs/tech-stack.md`, `specs/roadmap.md`, `specs/**/requirements.md`, `CHANGELOG.md` |

Not enforced, on purpose:

- **Committed migrations.** A deny rule on the migrations folder would also block creating new ones.
  The rule stays in `AGENTS.md` and `tech-stack.md`.
- **Test-first, no unlisted dependencies, stay inside the current feature.** These need judgement, not a pattern.

Deny rules beat allow rules in every settings file, so a personal `.claude/settings.local.json` can't loosen them.
Pattern rules on shell commands are best-effort (a command hidden inside a script won't match); they catch
mistakes, they are not a security boundary.

## Updating a project created from the old template

1. Create a branch: `git switch -c chore/claude-code`.
2. Move the skills: `git mv .agents/skills .claude/skills` (create `.claude/` first if needed).
   If you added your own skills under `.agents/skills/`, they move with the folder.
3. Copy `CLAUDE.md`, `.claude/settings.json`, `.claude/hooks/` and `.gitignore` from this template.
   If the project already has a `CLAUDE.md`, add the `@AGENTS.md` and three `@specs/…` lines to it instead.
4. In `AGENTS.md`, replace `.agents/skills/` with `.claude/skills/` and update the line that says
   how the constitution is loaded.
5. In `specs/tech-stack.md`, update the repository layout block (add `CLAUDE.md` and `.claude/`,
   replace `.agents/skills/`). This is a constitution change: give it its own commit with the reason.
6. If your project has no `examples/` folder, remove `Edit(/examples/**)` from `.claude/settings.json`.
7. Keep `opencode.json` if anyone still uses OpenCode; otherwise delete it.
8. Check it works (next section), then commit, open a PR, and merge it yourself.

## Check that it works

Start Claude Code in the project folder and check:

- [ ] `/context` lists `CLAUDE.md`, `AGENTS.md`, `specs/mission.md`, `specs/tech-stack.md` and `specs/roadmap.md` under memory files.
- [ ] Typing `/` shows `constitution`, `feature-spec`, `clarify-spec` and `changelog`.
- [ ] `/hooks` lists the `PreToolUse` hook; `/permissions` lists the deny and ask rules.
- [ ] On `main`, asking Claude to commit anything is blocked with "Blocked: you are on main".
- [ ] Asking Claude to edit a file in `examples/` is refused.
- [ ] Asking Claude to edit `specs/roadmap.md` shows a permission prompt, even in accept-edits mode.

The first time you open the project, Claude Code asks you to trust the folder; project hooks and settings only
apply after that.

## How the workflow maps, step by step

| Step | In OpenCode | In Claude Code |
|------|-------------|----------------|
| Constitution | Plan agent, "ask me in one message" | Default mode, `/constitution`, AskUserQuestion interview |
| Feature spec + clarify | Plan agent | Default mode, `/feature-spec` (runs `clarify-spec`) |
| Review `plan.md` | Plan agent | Plan mode (read-only); write the outcome into `plan.md` afterwards |
| Tests first + implement | Build agent | Accept-edits or auto mode |
| Review | Subagents | Subagents, or the built-in `/code-review` |
| Changelog + PR | Build agent | `/changelog`, then open the PR (merging is blocked) |

One trap: plan mode keeps its own plan outside the repo. It doesn't replace the feature's
`specs/YYYY-MM-DD-<feature>/plan.md`, which stays the plan you approve and the agent ticks off. `CLAUDE.md` says so.

## Going back, or using both

Both agents can share the repo: OpenCode reads `AGENTS.md`, `opencode.json` and `.claude/skills/`, and ignores
`CLAUDE.md` and `.claude/settings.json`. The guardrails only apply in Claude Code; in OpenCode the boundaries are
instructions, as before. Running the same prompt in both agents on the same repo is a good check that the specs,
not the chat, carry the project (prompts.md, step 12).
