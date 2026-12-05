# AGENTS.md

Entry point for coding agents. The project constitution lives in `specs/`
(OpenCode loads the first three automatically through `opencode.json`):

| File                  | Answers      | Read it for                                              |
|-----------------------|--------------|----------------------------------------------------------|
| `specs/mission.md`    | Why          | Purpose, users, principles, scope                        |
| `specs/tech-stack.md` | How          | Technologies, layout, architecture, test & Git rules, commands |
| `specs/roadmap.md`    | When         | Feature order, which feature is current                  |
| `CHANGELOG.md`        | What shipped | What already exists, by date; past deviations and lessons |
| `backlog/`            | What might come | Dated research notes for ideas not yet on the roadmap |

If `specs/mission.md` still starts with **TEMPLATE**, the project has no constitution yet:
run the `constitution` skill before anything else.

`examples/` holds specs from a sample project. They show the expected structure and level of detail only:
they are not this project's specs, rules or stack. Never build from them or edit them.

Each roadmap phase has its own folder `specs/YYYY-MM-DD-<feature-name>/`:
`requirements.md` (what, with IDs R1…, NF1…), `plan.md` (how, numbered task groups) and `validation.md`
(definition of done, checks V01… mapped to requirement IDs).

When asked to research an option that isn't a current feature, save the result as
`backlog/YYYY-MM-DD-<topic>.md` (rules in `backlog/README.md`). When drafting a feature spec,
read any backlog note on the same topic first.

## Skills (in `.agents/skills/`) and prompts

Ready-to-use prompts for each step are in `prompts.md`.

| Skill          | Use it to                                                                  |
|----------------|----------------------------------------------------------------------------|
| `constitution` | Write mission / tech-stack / roadmap — for a new project or an existing codebase |
| `feature-spec` | Scaffold the next feature folder                                           |
| `clarify-spec` | Find ambiguities in a feature's `requirements.md` before planning          |
| `changelog`    | Update `CHANGELOG.md` with what shipped, before merging                    |

Documentation tools for multi-package projects live in `.opencode/` (OpenCode V2): the `/doc-map` and
`/doc-loop` commands, and the `doc-writer` and `doc-reviewer` subagents. They write package pages
(`docs/packages/`) and methodology pages (`docs/methodology/`). `doc-writer` edits only `docs/`,
and `doc-reviewer` is read-only. Prompts are in `prompts.md`, section 14.

## Feature workflow

1. Read the constitution files above and the latest entries of `CHANGELOG.md`.
2. Find the **current** feature in `specs/roadmap.md` and open its folder.
3. If `requirements.md` is not **approved**: run `clarify-spec`, then stop and wait for answers.
4. Read `requirements.md`, then `plan.md`, then `validation.md`.
   If anything is still unclear, add it under "Open questions" in `plan.md` and stop.
5. Wait for the human to approve `plan.md`.
6. Create the feature branch. Write the tests from `validation.md` first, named after the behaviour
   they check, and write each test's name next to its check in `validation.md`; confirm they fail.
7. Implement task group by task group, ticking checkboxes in `plan.md`, committing after each group.
   If the code has to differ from `plan.md`, update `plan.md` in the same commit.
   If it would differ from `requirements.md`, stop and ask first.
8. Run every check in `validation.md` and report using its report format.
9. When the human confirms, update `CHANGELOG.md` (`changelog` skill) and open the PR.
10. Stop. Merging and replanning are done by the human.

## Boundaries — do NOT

- Change `mission.md`, `tech-stack.md`, `roadmap.md` or any `requirements.md` unless asked
  (the edits a skill describes count as asked: `clarify-spec` adds clarifications,
  `feature-spec` updates the roadmap row for its phase).
- Start coding before `requirements.md` is approved and `plan.md` is approved.
- Add a dependency not listed in `tech-stack.md` without asking first.
- Edit already-committed database migrations (their folder is given in `tech-stack.md`).
- Build anything outside the current feature spec.
- Delete or weaken a test to make a change pass.
- Put spec references (requirement or check IDs, spec folder paths, phase names) in code, comments,
  docstrings or test names. Specs point to code, never the other way round (rule in `tech-stack.md`).
- Commit to `main` or merge a pull request.
- Edit or delete existing entries in `CHANGELOG.md` (add new entries only).
