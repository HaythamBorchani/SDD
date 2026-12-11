# AGENTS.md

Entry point for coding agents working on **SDD Bench**. This repo is developed with
[OpenSpec](https://github.com/Fission-AI/OpenSpec) v2.3.0 in **autonomous mode**: the agent proposes,
implements and archives changes on its own, records its assumptions, and the owner reviews the
result through the HTML hub and the pull request. Why OpenSpec: `docs/decisions/2026-12-11-project-methodology.md`.

| File / folder          | Answers          | Read it for                                                   |
|------------------------|------------------|---------------------------------------------------------------|
| `specs/mission.md`     | Why              | Purpose, users, principles, scope                             |
| `specs/tech-stack.md`  | How              | Technologies, layout, architecture, test and Git rules, commands |
| `specs/roadmap.md`     | When             | Order of work; which row is current                           |
| `openspec/specs/`      | What exists      | Living specs of each capability (grow as changes are archived) |
| `openspec/changes/`    | What is changing | One folder per change: proposal, delta specs, design, tasks   |
| `openspec/config.yaml` | Rules            | Project context and per-artifact rules for OpenSpec           |
| `docs/index.html`      | Review           | The owner's hub: links to every document and decision         |
| `CHANGELOG.md`         | What shipped     | By date; deviations and lessons                               |
| `backlog/`             | What might come  | Dated research notes not yet on the roadmap                   |

`examples/` holds specs from a sample project in the DeepLearning.AI course format: reference only,
never edit or build from it. The DeepLearning.AI course template this repo started from is preserved
at the git tag `dlai-template-v1` (it is also a benchmark arm).

## Workflow (autonomous)

1. Read the constitution files and the latest `CHANGELOG.md` entries. Find the current row in `specs/roadmap.md`.
2. Create a branch `change/<change-id>` from `main`.
3. `/openspec-propose <what the roadmap row asks for>`. Answer your own open points from the constitution
   and research docs; record each one under "Assumptions" in the proposal. Do not wait for approval.
4. `openspec validate <change-id> --strict` until it passes.
5. `/openspec-apply-change <change-id>`: tests first in every task group, then code; commit after each group.
6. Run the full test suite and linters.
7. `openspec archive <change-id> --yes`, update `CHANGELOG.md` (`changelog` skill), the roadmap row and
   the links in `docs/index.html`.
8. Push and open the pull request. Its description links the change folder and the HTML hub.
9. The owner reviews and merges (or tells the agent to merge). Then move to the next roadmap row.

Documentation-only roadmap rows (research, decisions) skip steps 3–5: write the document, link it from
`docs/index.html`, and record the decision under `docs/decisions/`.

## Skills

| Skill (`.agents/skills/`, mirrored in `.claude/skills/`) | Use it to |
|------------------|-----------------------------------------------------------------|
| `openspec-explore` | Investigate the codebase and an idea before proposing         |
| `openspec-propose` | Create a change with proposal, delta specs, design and tasks  |
| `openspec-apply-change` | Implement a change's tasks                               |
| `openspec-update-change` | Revise a change's artifacts                             |
| `openspec-archive-change`, `openspec-sync-specs` | Merge deltas into the living specs (prefer the CLI archive) |
| `constitution`     | Revise `mission.md`, `tech-stack.md`, `roadmap.md`              |
| `changelog`        | Add the `CHANGELOG.md` entry for what shipped                   |

## Stop and ask only for

- Spending API money on benchmark runs (any `--live` command).
- Publishing outside the repo, deleting remote data, or force-pushing.
- Changing `specs/mission.md` scope.

## Boundaries — do NOT

- Commit to `main` directly.
- Add a dependency not listed in `specs/tech-stack.md` without recording it in the change's design and the tech stack.
- Delete or weaken a test to make a change pass.
- Put change ids, requirement names or spec paths in code, comments, docstrings or test names.
- Edit existing `CHANGELOG.md` entries (add new ones only) or archived changes.
