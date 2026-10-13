# Recipe Box — a spec-driven development starter

A small FastAPI project set up for spec-driven development with **OpenCode**
(it also works with other agents that read `AGENTS.md` and `.agents/skills/`).
The code doesn't exist yet: the specs are the starting point, and the agent builds from them.

## What's in here

| File | Role in the workflow | Who owns it |
|------|----------------------|-------------|
| `AGENTS.md` | Entry point: file map, skills, workflow, boundaries. OpenCode reads it every session. | Human |
| `opencode.json` | Auto-loads `mission.md`, `tech-stack.md`, `roadmap.md` into every OpenCode session. | Human |
| `specs/mission.md` | **Constitution — why**: purpose, users, principles, in/out of scope. | Human |
| `specs/tech-stack.md` | **Constitution — how**: stack, layout, architecture, test-first & Git rules, commands. | Human |
| `specs/roadmap.md` | **Constitution — when**: phased features, current feature, MVP, replanning checklist. | Human |
| `CHANGELOG.md` | **Memory**: what shipped, under date headings; deviations and lessons per feature. | Agent drafts, human approves |
| `backlog/` | **Research notes**: dated notes on ideas not yet on the roadmap (options, trade-offs, a recommendation). | Agent drafts, human reviews |
| `prompts.md` | Ready-to-use prompts for every step, following the course's lessons, adapted for OpenCode. | Human |
| `specs/2026-10-13-recipe-crud/requirements.md` | **What**: stories, data, requirements with IDs (R1…, NF1…), out of scope, clarifications. | Human |
| `specs/2026-10-13-recipe-crud/plan.md` | **How**: branch, files mapped to IDs, numbered task groups (tests first), decisions, open questions. | Agent drafts, human approves |
| `specs/2026-10-13-recipe-crud/validation.md` | **Done**: checks V01… tagged with requirement IDs, coverage table, commands, report format. | Human (agent may propose) |

### Skills (`.agents/skills/`, found automatically by OpenCode)

| Skill | When to use it |
|-------|----------------|
| `constitution` | Start of a project: interviews you (new project) or documents the code (existing project). |
| `feature-spec` | Start of each feature: scaffolds the three spec files with IDs and templates. |
| `clarify-spec` | Before planning: lists ambiguities in `requirements.md` for you to answer. |
| `changelog` | End of each feature, before merging: updates `CHANGELOG.md` with what shipped and lessons learned. |

## The loop

```
constitution ─► feature-spec ─► clarify-spec ─► approve requirements
                     ▲                                │
                     │                                ▼
       replan ◄─ changelog + PR ◄─ validate ◄─ tests first ─► implement ◄─ approve plan
```

## How to run it in OpenCode

1. **Copy this folder** into a new git repo and commit it on `main`.
2. **Start OpenCode** in the folder. The constitution is already loaded via `opencode.json`.
3. **Clarify the spec:**
   > Use the clarify-spec skill on specs/2026-10-13-recipe-crud.

   Answer the questions, then tell it to mark the requirements as approved.
4. **Review the plan:**
   > Read AGENTS.md and review specs/2026-10-13-recipe-crud/plan.md. Add open questions. Don't write code yet.
5. **Build it test-first:**
   > The plan is approved. Follow the feature workflow in AGENTS.md: branch, tests first, then implement task group by task group.
6. **Check the report** against `validation.md`, especially the coverage table. Re-prompt until every check is ✅.
7. **Record and ship:**
   > Use the changelog skill, then open the PR.

   Review and merge the PR yourself.
8. **Replan** with the checklist at the bottom of `specs/roadmap.md`, then use `feature-spec` for the next phase.

For every other situation (changing course mid-feature, reviews, adding a project-wide rule), see `prompts.md`.

**Tip:** Use OpenCode's **Plan** agent (press Tab to switch) for steps 3–4. By default it asks your permission
before any file edit or shell command, so it can't start implementing early. Approve its edits to the spec
files only. Switch back to **Build** for step 5.

## Using this on an existing project

Copy only `AGENTS.md`, `opencode.json`, `prompts.md` and `.agents/skills/` into your repo, then:
> Use the constitution skill. This is an existing codebase.

The agent documents what's already there (stack, real conventions, known inconsistencies)
instead of inventing ideal rules. From there, continue with `feature-spec` for your next change.

## Conventions (same as the course)

- Feature spec folders and branches are named by date: `specs/2026-10-13-recipe-crud/`, `feature/2026-10-13-recipe-crud`.
- Each roadmap row is one small phase: one branch, one spec folder, one merge.
- `CHANGELOG.md` lives in the project root, grouped by date, and is updated before every merge.

## Tips

- If the agent keeps making the same mistake, add a rule to `specs/tech-stack.md`.
- Keep each feature small enough that one validation run covers it.
- Numbers beat adjectives: "under 200 ms" is a requirement, "fast" is not.
- If a requirement has no validation check, it isn't really required — add the check or remove the requirement.
