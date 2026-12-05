# Spec-driven development template (OpenCode)

A starting point for building any project with a coding agent, following the DeepLearning.AI course
*Spec-Driven Development with Coding Agents*. It is set up for **OpenCode**, and also works with
other agents that read `AGENTS.md` and `.agents/skills/`.

There is no application code and no stack: the `constitution` skill writes your project's specs,
and the agent builds from them one small, tested feature at a time.

## Start a new project from this template

```bash
gh repo create my-project --template HaythamBorchani/SDD --private --clone
cd my-project
```

Or click **Use this template** on GitHub. Then follow "How to run it in OpenCode" below.

## What's in here

| File | Role in the workflow | Who owns it |
|------|----------------------|-------------|
| `AGENTS.md` | Entry point: file map, skills, workflow, boundaries. OpenCode reads it every session. | Human |
| `opencode.json` | Auto-loads `mission.md`, `tech-stack.md`, `roadmap.md` into every OpenCode session. | Human |
| `specs/mission.md` | **Constitution — why**: purpose, users, principles, in/out of scope. *Template until you run `constitution`.* | Human |
| `specs/tech-stack.md` | **Constitution — how**: stack, layout, architecture, test-first & Git rules, commands. *Template.* | Human |
| `specs/roadmap.md` | **Constitution — when**: phased features, current feature, MVP, replanning checklist. *Template.* | Human |
| `specs/YYYY-MM-DD-<feature>/` | One folder per feature: `requirements.md` (what, IDs R1…, NF1…), `plan.md` (how, task groups), `validation.md` (done, checks V01…). Created by `feature-spec`. | Human / agent drafts plan |
| `CHANGELOG.md` | **Memory**: what shipped, under date headings; deviations and lessons per feature. | Agent drafts, human approves |
| `backlog/` | **Research notes**: dated notes on ideas not yet on the roadmap (options, trade-offs, a recommendation). | Agent drafts, human reviews |
| `prompts.md` | Ready-to-use prompts for every step, following the course's lessons, adapted for OpenCode. | Human |
| `examples/recipe-box/` | A filled-in constitution and feature spec (FastAPI REST API), for reference only. | — |

### Skills (`.agents/skills/`, found automatically by OpenCode)

| Skill | When to use it |
|-------|----------------|
| `constitution` | Start of a project: interviews you (new project) or documents the code (existing project). |
| `feature-spec` | Start of each feature: scaffolds the three spec files with IDs and templates. |
| `clarify-spec` | Before planning: lists ambiguities in `requirements.md` for you to answer. |
| `changelog` | End of each feature, before merging: updates `CHANGELOG.md` with what shipped and lessons learned. |

### Documentation agents (`.opencode/`, OpenCode V2)

For projects made of many packages. The tools write two kinds of page from the real files:
**package pages** (`docs/packages/<package>.md`, a reference for each package) and **methodology pages**
(`docs/methodology/<topic>.md`, how and why the project does something from start to finish: a workflow,
a pipeline, a process). A separate read-only reviewer scores each page and sends it back until it passes.

| File | Role |
|------|------|
| `.opencode/commands/doc-map.md` | `/doc-map`: writes `docs/doc-map.md`. It lists the packages in dependency order with a Mermaid graph, the shared external dependencies, the proposed methodology topics with their sources, a shared glossary, and every place where process files and code disagree. |
| `.opencode/agents/doc-writer.md` | Subagent that writes or fixes one page, with a separate layout for each kind. It can edit only `docs/`. It never invents a rationale: a missing one is written as "not recorded" for a human to fill in. |
| `.opencode/agents/doc-reviewer.md` | Read-only subagent that scores a page in a fixed `KIND / SCORES / SCORE_GLOBAL / VERDICT / REMARKS` format. Package pages are scored on accuracy, completeness, consistency, clarity and concision. Methodology pages are scored on accuracy, completeness, consistency, clarity and rationale. |
| `.opencode/commands/doc-loop.md` | `/doc-loop <package>`, `/doc-loop methodology <topic>`, `/doc-loop packages`, `/doc-loop methodology` or `/doc-loop all`: write → review → fix until `PASS` (global ≥ 8 and no criterion < 7). It stops after 5 rounds, or earlier if the score stops going up. |

Give the reviewer a different model from the writer so it doesn't grade its own style: uncomment `model:`
in `doc-reviewer.md` and paste an ID from `opencode models`. Usage prompts are in `prompts.md`, section 14.

## The loop

```
constitution ─► feature-spec ─► clarify-spec ─► approve requirements
                     ▲                                │
                     │                                ▼
       replan ◄─ changelog + PR ◄─ validate ◄─ tests first ─► implement ◄─ approve plan
```

## How to run it in OpenCode

1. **Start OpenCode** in the project folder. The constitution files are loaded via `opencode.json`.
2. **Write the constitution:**
   > We are building <one-sentence description>. Use the constitution skill to create specs/mission.md,
   > specs/tech-stack.md and specs/roadmap.md. The roadmap must be split into very small phases of work.
   > Ask me your questions first and wait for my answers before writing any file.

   Review and edit the three files, then commit them on a branch and merge.
3. **Spec the first feature:**
   > Use the feature-spec skill on the next phase in specs/roadmap.md.

   It creates the branch and `specs/YYYY-MM-DD-<feature>/`, then runs `clarify-spec`.
   Answer the questions, then tell it to mark the requirements as approved.
4. **Review the plan:**
   > Read AGENTS.md and review specs/<feature-folder>/plan.md. Add open questions. Don't write code yet.
5. **Build it test-first:**
   > The plan is approved. Follow the feature workflow in AGENTS.md: tests first, then implement task group by task group.
6. **Check the report** against `validation.md`, especially the coverage table. Re-prompt until every check is ✅.
7. **Record and ship:**
   > Use the changelog skill, then open the PR.

   Review and merge the PR yourself.
8. **Replan** with the checklist at the bottom of `specs/roadmap.md`, then use `feature-spec` for the next phase.

For every other situation (changing course mid-feature, reviews, adding a project-wide rule), see `prompts.md`.

**Tip:** Use OpenCode's **Plan** agent (press Tab to switch) for steps 2–4. By default it asks your permission
before any file edit or shell command, so it can't start implementing early. Approve its edits to the spec
files only. Switch back to **Build** for step 5.

## Using this on an existing project

Copy `AGENTS.md`, `opencode.json`, `prompts.md`, `.agents/skills/`, `.opencode/`, `backlog/` and `specs/` into your repo, then:
> This is an existing codebase. Use the constitution skill to document it in specs/.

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
- Once your own specs have a few features, you can delete `examples/`.
