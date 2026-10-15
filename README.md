# Spec-driven development template (Claude Code)

A starting point for building any project with a coding agent, following the DeepLearning.AI course
*Spec-Driven Development with Coding Agents*. It is set up for **Claude Code**, and still works with
**OpenCode** and other agents that read `AGENTS.md`. Moving from the earlier OpenCode-only version?
See [MIGRATING-FROM-OPENCODE.md](MIGRATING-FROM-OPENCODE.md).

There is no application code and no stack: the `constitution` skill writes your project's specs,
and the agent builds from them one small, tested feature at a time.

## Start a new project from this template

```bash
gh repo create my-project --template HaythamBorchani/SDD --private --clone
cd my-project
```

Or click **Use this template** on GitHub. Then follow "How to run it in Claude Code" below.

## What's in here

| File | Role in the workflow | Who owns it |
|------|----------------------|-------------|
| `AGENTS.md` | Entry point: file map, skills, workflow, boundaries. Shared by every agent. | Human |
| `CLAUDE.md` | Claude Code entry point: imports `AGENTS.md`, `mission.md`, `tech-stack.md`, `roadmap.md` into every session, plus a few Claude Code notes. | Human |
| `.claude/settings.json` | Claude Code permissions and a hook that enforce the boundaries in `AGENTS.md` (see below). | Human |
| `opencode.json` | Same auto-loading for OpenCode. Delete it if you only use Claude Code. | Human |
| `specs/mission.md` | **Constitution — why**: purpose, users, principles, in/out of scope. *Template until you run `constitution`.* | Human |
| `specs/tech-stack.md` | **Constitution — how**: stack, layout, architecture, test-first & Git rules, commands. *Template.* | Human |
| `specs/roadmap.md` | **Constitution — when**: phased features, current feature, MVP, replanning checklist. *Template.* | Human |
| `specs/YYYY-MM-DD-<feature>/` | One folder per feature: `requirements.md` (what, IDs R1…, NF1…), `plan.md` (how, task groups), `validation.md` (done, checks V01…). Created by `feature-spec`. | Human / agent drafts plan |
| `CHANGELOG.md` | **Memory**: what shipped, under date headings; deviations and lessons per feature. | Agent drafts, human approves |
| `backlog/` | **Research notes**: dated notes on ideas not yet on the roadmap (options, trade-offs, a recommendation). | Agent drafts, human reviews |
| `prompts.md` | Ready-to-use prompts for every step, following the course's lessons. | Human |
| `examples/recipe-box/` | A filled-in constitution and feature spec (FastAPI REST API), for reference only. | — |

### Skills (`.claude/skills/`, found automatically by Claude Code and OpenCode)

| Skill | When to use it |
|-------|----------------|
| `/constitution` | Start of a project: interviews you (new project) or documents the code (existing project). |
| `/feature-spec` | Start of each feature: scaffolds the three spec files with IDs and templates. |
| `/clarify-spec` | Before planning: lists ambiguities in `requirements.md` for you to answer. |
| `/changelog` | End of each feature, before merging: updates `CHANGELOG.md` with what shipped and lessons learned. |

In Claude Code you can type the slash command or just ask ("use the feature-spec skill…").

### Guardrails (`.claude/settings.json`)

| Rule in `AGENTS.md` | How Claude Code enforces it |
|---------------------|-----------------------------|
| Never merge a pull request | `gh pr merge` is denied |
| Never commit to `main` | A `PreToolUse` hook blocks `git commit` while on `main`; `git push origin main` is denied |
| Never edit `examples/` | Edits under `examples/` are denied |
| Don't change the constitution, a `requirements.md` or old `CHANGELOG.md` entries unless asked | Claude asks before editing these files, even in auto-accept mode |

The other rules (test-first, no unlisted dependencies, never edit committed migrations) stay as
instructions in `AGENTS.md` and `tech-stack.md`; they need judgement, not a pattern.

## The loop

```
constitution ─► feature-spec ─► clarify-spec ─► approve requirements
                     ▲                                │
                     │                                ▼
       replan ◄─ changelog + PR ◄─ validate ◄─ tests first ─► implement ◄─ approve plan
```

## How to run it in Claude Code

1. **Start Claude Code** in the project folder (`claude`, or the VS Code / desktop app).
   `CLAUDE.md` loads `AGENTS.md` and the constitution. Run `/context` to check they are listed under memory files.
2. **Write the constitution:**
   > We are building <one-sentence description>. Use the constitution skill to create specs/mission.md,
   > specs/tech-stack.md and specs/roadmap.md. The roadmap must be split into very small phases of work.
   > Interview me with the AskUserQuestion tool and wait for my answers before writing any file.

   Review and edit the three files, then commit them on a branch and merge.
3. **Spec the first feature:** `/feature-spec` (it picks the next phase in `specs/roadmap.md`).

   It creates the branch and `specs/YYYY-MM-DD-<feature>/`, then runs `clarify-spec`.
   Answer the questions, then tell it to mark the requirements as approved.
4. **Review the plan** in plan mode (see the tip below):
   > Read AGENTS.md and review specs/<feature-folder>/plan.md. List open questions. Don't write code yet.
5. **Build it test-first** (switch to accept-edits or auto mode):
   > The plan is approved. Follow the feature workflow in AGENTS.md: tests first, then implement task group by task group.
6. **Check the report** against `validation.md`, especially the coverage table. Re-prompt until every check is ✅.
7. **Record and ship:**
   > Use the changelog skill, then open the PR.

   Review and merge the PR yourself.
8. **Replan** with the checklist at the bottom of `specs/roadmap.md`, then use `/feature-spec` for the next phase.

For every other situation (changing course mid-feature, reviews, adding a project-wide rule), see `prompts.md`.

**Tip — permission modes** (cycle with **Shift+Tab**):

| Steps | Mode | Why |
|-------|------|-----|
| 2–3 (write specs) | **Default** (asks before every edit) | Approve edits to `specs/` only, so it can't start implementing early. |
| 4 (review the plan) | **Plan mode** | Read-only: it can read and ask questions but can't change files. Ask it to write the outcome into the feature's `plan.md` after you leave plan mode. |
| 5–7 (build, validate, ship) | **Accept edits** or **auto** | Fewer prompts; the guardrails above still apply. |

### Using OpenCode instead

Everything except `CLAUDE.md` and `.claude/settings.json` works in OpenCode too: it reads `AGENTS.md`,
loads the constitution through `opencode.json` and finds the skills in `.claude/skills/`.
Use its **Plan** agent (Tab) for steps 2–4 and **Build** for step 5. The guardrails are not enforced there,
only written in `AGENTS.md`.

## Using this on an existing project

Copy `AGENTS.md`, `CLAUDE.md`, `.claude/`, `prompts.md`, `backlog/` and `specs/` into your repo
(plus `opencode.json` if you use OpenCode), and add the lines from `.gitignore`. If your repo already has a
`CLAUDE.md`, add the `@` import lines from this one to yours instead of replacing it. Then:
> This is an existing codebase. Use the constitution skill to document it in specs/.

The agent documents what's already there (stack, real conventions, known inconsistencies)
instead of inventing ideal rules. From there, continue with `/feature-spec` for your next change.

## Conventions (same as the course)

- Feature spec folders and branches are named by date: `specs/2026-10-13-recipe-crud/`, `feature/2026-10-13-recipe-crud`.
- Each roadmap row is one small phase: one branch, one spec folder, one merge.
- `CHANGELOG.md` lives in the project root, grouped by date, and is updated before every merge.

## Tips

- If the agent keeps making the same mistake, add a rule to `specs/tech-stack.md`.
- If a rule must never be broken and can be matched by a pattern, enforce it in `.claude/settings.json` too.
- Keep each feature small enough that one validation run covers it.
- Numbers beat adjectives: "under 200 ms" is a requirement, "fast" is not.
- If a requirement has no validation check, it isn't really required — add the check or remove the requirement.
- Once your own specs have a few features, you can delete `examples/` (and its deny rule in `.claude/settings.json`).
