# OpenSpec (Fission-AI/OpenSpec): change-based, brownfield-first spec-driven development

Research date: 2026-12-10. Current release: **v2.3.0 (2026-12-02)**. Primary sources are the GitHub repo (README, `docs/`, `docs-lab/`, `schemas/`, `src/core/templates/`), the release notes, and openspec.dev.

**Warning about sources.** The repo's `docs/` folder is behind the product. It still uses the 1.x `/opsx:*` command names. The `docs-lab/` folder, the README and openspec.dev/docs describe 2.x, where the workflows ship as skills named `openspec-*`. When the two disagree, these notes follow the 2.x sources and point out the difference.

---

## 1. Core model: source-of-truth specs vs. change folders, delta format

### Takeaway
OpenSpec keeps two folders. `openspec/specs/<capability>/spec.md` holds the current behaviour of the system. `openspec/changes/<change-id>/` holds each proposed change: `proposal.md`, an optional `design.md`, `tasks.md`, an optional `.openspec.yaml`, and **delta specs** under `specs/<capability>/spec.md`. A delta spec uses `## ADDED|MODIFIED|REMOVED|RENAMED Requirements` sections made of `### Requirement:` blocks. Each requirement uses SHALL/MUST and has at least one `#### Scenario:` with WHEN/THEN bullets. Archiving merges the deltas into `specs/` and moves the change to `changes/archive/YYYY-MM-DD-<id>/`.

### Cited Findings
- The model in five ideas: (1) specs are the truth, in `openspec/specs/` organised by domain; (2) a change is one unit of work in `openspec/changes/`; (3) delta specs describe what is changing, "not the whole world" ("You describe the diff, not the destination"); (4) artifacts build on each other, proposal → specs → design → tasks → implement; (5) archiving folds the change back into the truth. — [docs/overview.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/overview.md)
- The four stated principles are "fluid not rigid", "iterative not waterfall", "easy not complex" and "brownfield-first". Deltas are called "the key concept that makes OpenSpec work for brownfield development". — [docs/concepts.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md)
- Layout of a change folder: `proposal.md` (why and what), `design.md` (how), `tasks.md` (checklist), `.openspec.yaml` (optional metadata: schema, created, skip_specs, retire_capabilities, plus your own `x-*` keys), and `specs/<domain>/spec.md` (deltas). — [docs/concepts.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md)
- Main spec format: `# <X> Specification`, then `## Purpose`, then `## Requirements`, with `### Requirement: <name>` and `#### Scenario: <name>` using GIVEN/WHEN/THEN/AND bullets. RFC 2119 keywords: MUST/SHALL are absolute, SHOULD is recommended, MAY is optional. — [docs/concepts.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md)
- What happens to each delta section on archive:
  - ADDED is appended to the main spec.
  - MODIFIED replaces the existing requirement.
  - REMOVED is deleted. Removing a capability's last requirement deletes its spec file, but only when `.openspec.yaml` sets `retire_capabilities: true`.
  - `## Purpose` seeds the Purpose of a new capability's spec and is ignored when the spec already exists.
  - Source: [docs/concepts.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md), [docs/writing-specs.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/writing-specs.md)
- Rules the built-in `spec-driven` schema gives the agent (exact wording):
  - "MODIFIED Requirements: Changed behavior - MUST include full updated content."
  - "REMOVED Requirements: Deprecated features - MUST include **Reason** and **Migration**."
  - "RENAMED Requirements: Name changes only - use FROM:/TO: format."
  - "Each requirement: `### Requirement: <name>`"
  - "Use SHALL/MUST for normative requirements (avoid should/may)"
  - "Scenarios MUST use exactly 4 hashtags (`####`). Using 3 hashtags or bullets will fail silently."
  - "Every requirement MUST have at least one scenario."
  - A scenario needs a WHEN/GIVEN step and a THEN step, otherwise `validate --strict` fails.
  - A requirement description of more than 500 characters gets a warning, which fails under `--strict`.
  - Source: [schemas/spec-driven/schema.yaml](https://github.com/Fission-AI/OpenSpec/blob/main/schemas/spec-driven/schema.yaml)
- How to write a MODIFIED requirement: locate the existing requirement, copy the ENTIRE block (header through all scenarios), paste it under `## MODIFIED Requirements` and edit it, keeping the header text identical (whitespace-insensitive). "Using MODIFIED with partial content loses detail at archive time. If adding new concerns without changing existing behavior, use ADDED instead." — [schemas/spec-driven/schema.yaml](https://github.com/Fission-AI/OpenSpec/blob/main/schemas/spec-driven/schema.yaml)
- A delta for a new capability must open with `## Purpose` (50 characters or more, or `--strict` flags it). Without it, archive writes a `TBD` placeholder. — [schemas/spec-driven/schema.yaml](https://github.com/Fission-AI/OpenSpec/blob/main/schemas/spec-driven/schema.yaml)
- Canonical delta example from the schema:
  ```
  ## ADDED Requirements
  ### Requirement: User can export data
  The system SHALL allow users to export their data in CSV format.
  #### Scenario: Successful export
  - **WHEN** user clicks "Export" button
  - **THEN** system downloads a CSV file with all user data
  ## REMOVED Requirements
  ### Requirement: Legacy export
  **Reason**: Replaced by new export system
  **Migration**: Use new export endpoint at /api/v2/export
  ```
  — [schemas/spec-driven/schema.yaml](https://github.com/Fission-AI/OpenSpec/blob/main/schemas/spec-driven/schema.yaml)
- Templates:
  - The proposal template has `## Why`, `## What Changes`, `## Capabilities` (split into `### New Capabilities` and `### Modified Capabilities`, each a list of `<capability-path>` entries) and `## Impact`.
  - The design template has Context, Goals / Non-Goals, Decisions, and Risks / Trade-offs. The schema instruction also lists Migration Plan and Open Questions.
  - The tasks template has `## N. <Group>` headings and `- [ ] N.M` checkboxes.
  - Source: [schemas/spec-driven/templates/](https://github.com/Fission-AI/OpenSpec/tree/main/schemas/spec-driven/templates)
- The proposal's Capabilities section "creates the contract between proposal and specs phases". Before filling it in, the agent must run `openspec list --specs` and `openspec show "<spec-id>" --type spec`, and reuse existing capability paths. A change with zero deltas fails `openspec validate` unless `.openspec.yaml` sets `skip_specs: true` (for a pure refactor, tooling or docs change). — [schemas/spec-driven/schema.yaml](https://github.com/Fission-AI/OpenSpec/blob/main/schemas/spec-driven/schema.yaml)
- Task rules:
  - Each task MUST be a `- [ ] X.Y` checkbox.
  - Each task MUST state how to verify completion.
  - Each group MUST land its own tests and docs ("Do NOT collect testing or documentation into a final group").
  - Apply parses the checkboxes to track progress.
  - `design.md` is conditional ("create only if" the change is cross-cutting, adds a new dependency, has security, performance or migration complexity, or is ambiguous).
  - Source: [schemas/spec-driven/schema.yaml](https://github.com/Fission-AI/OpenSpec/blob/main/schemas/spec-driven/schema.yaml)
- Schemas define the artifact dependency graph. In `spec-driven`: proposal has no dependencies; specs and design each require proposal; tasks requires specs and design; apply requires tasks. "Dependencies are enablers, not gates." Custom schemas live in `openspec/schemas/` and are created with `openspec schema init|fork`. — [docs/concepts.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md), [schemas/spec-driven/schema.yaml](https://github.com/Fission-AI/OpenSpec/blob/main/schemas/spec-driven/schema.yaml)
- Brownfield adoption: "You do not document your whole codebase to start. You write specs only for what you're about to change." Specs start "nearly empty and accumulate". The docs advise: "Resist the urge to back-fill everything." Existing PRDs are "source material for exploration, not … specs to convert". — [docs/existing-projects.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/existing-projects.md)
- Spec content should be behaviour, not implementation: no class or function names, no library choices, no step-by-step plans. "If implementation can change without changing externally visible behavior, it likely does not belong in the spec." — [docs/concepts.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md)

### Inferences
- The spec format can be checked by a machine (header levels, required scenarios, keywords) through `openspec validate --strict`. A benchmark can therefore score spec well-formedness objectively, at no extra cost.
- Because specs grow only as changes are archived, a brownfield benchmark repo starts with an empty or partial `openspec/specs/`. The first change on any capability writes ADDED requirements, not MODIFIED ones.

### Gaps
- I did not inspect the parser's exact behaviour for RENAMED (`FROM:`/`TO:` syntax details) beyond the schema instruction.

---

## 2. Workflow and commands (proposal → review → apply → archive)

### Takeaway
In 2.x the default ("core") loop is:

```
[openspec-explore] → openspec-propose → (human reviews and edits the plan) → openspec-apply-change → [openspec-verify-change] → openspec-archive-change
```

Each workflow is an agent skill. The skills call the deterministic `openspec` CLI (`new change`, `status`, `instructions`, `validate`, `archive`, `list`, `show`) through `--json` for state and templates. Version 1.0 (Jan 2026) replaced the original fixed `/openspec:proposal|apply|archive` commands with the action-based "OPSX" commands (`/opsx:*`). Version 2.0 (Nov 2026) replaced those commands with skills (`/openspec-*`). Version 2.2 added a `/openspec` router skill.

### Cited Findings
- The README loop is `/openspec-explore` (optional) → `/openspec-propose <what>` → `/openspec-apply-change` → `/openspec-archive-change`. Propose creates `proposal.md`, `specs/`, `design.md` and `tasks.md`; archive moves the change to `openspec/changes/archive/<date>-<id>/` and updates the specs. "Your AI writes these; you review the plan before any code is written." — [README](https://github.com/Fission-AI/OpenSpec/blob/main/README.md)
- The core profile includes propose, explore, apply, update, sync and archive. The expanded set adds new, continue, ff, verify, bulk-archive and onboard (selected with `openspec config profile` and applied with `openspec update`). — [README](https://github.com/Fission-AI/OpenSpec/blob/main/README.md), [docs/supported-tools.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/supported-tools.md)
- Mapping from 1.x commands to 2.0 skills:

  | 1.x command | 2.0 skill |
  |---|---|
  | `/opsx:propose` | `openspec-propose` |
  | `/opsx:explore` | `openspec-explore` |
  | `/opsx:apply` | `openspec-apply-change` |
  | `/opsx:update` | `openspec-update-change` |
  | `/opsx:sync` | `openspec-sync-specs` |
  | `/opsx:archive` | `openspec-archive-change` |
  | `/opsx:new` | `openspec-new-change` |
  | `/opsx:continue` | `openspec-continue-change` |
  | `/opsx:ff` | `openspec-ff-change` |
  | `/opsx:verify` | `openspec-verify-change` |
  | `/opsx:bulk-archive` | `openspec-bulk-archive-change` |
  | `/opsx:onboard` | `openspec-onboard` |

  In Claude Code you type `/openspec-propose`; in Codex, `$openspec-propose`. You can also ask in plain language. — [openspec.dev/docs/upgrade-to-2](https://openspec.dev/docs/upgrade-to-2)
- What each workflow does:
  - **propose**: creates `openspec/changes/<name>/`, generates every artifact needed before implementation, and stops when the change is ready for apply.
  - **explore**: a thinking partner that "never writes code", and writes artifacts only when asked.
  - **new**: scaffolds the folder and `.openspec.yaml` only.
  - **continue**: creates the next ready artifact from the dependency graph.
  - **ff**: creates all planning artifacts in one pass.
  - **apply**: works through the unchecked tasks, writes code, runs tests and ticks `[x]`; it can resume.
  - **update**: revises planning artifacts only, never code, and "confirms every edit with you before writing".
  - **verify**: reports CRITICAL, WARNING and SUGGESTION issues across completeness, correctness and coherence; it "does not block archive".
  - **sync**: merges deltas into the main specs without archiving.
  - **archive**: checks artifacts and tasks (warns if incomplete), offers to sync, then moves the folder.
  - **bulk-archive**: archives several changes and resolves spec conflicts "agentically".
  - **onboard**: an 11-phase guided tutorial.
  - Source: [docs/commands.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/commands.md)
- The propose skill enforces a hard **planning boundary**: "The user request that selected or triggered this workflow authorizes planning only, even if it asks to build or fix something. Do not edit project code. After the planning artifacts are complete, stop … Wait for a new user request after the artifacts are presented; then start the apply workflow." — [src/core/templates/workflows/propose.ts](https://github.com/Fission-AI/OpenSpec/blob/main/src/core/templates/workflows/propose.ts)
- Propose internally runs `openspec instructions create --json`, then `openspec new change "<name>"`, then a loop of `openspec status --change "<name>" --json` and `openspec instructions <artifact-id> --change "<name>" --json`, writing each artifact. It asks the user about "ambiguity that would materially affect scope, externally observable behavior, compatibility, or acceptance criteria"; for minor details it assumes and records the assumption. — [propose.ts](https://github.com/Fission-AI/OpenSpec/blob/main/src/core/templates/workflows/propose.ts)
- Apply runs `openspec status --change <name> --json` and `openspec instructions apply --change <name> --json`, which returns `contextFiles`, progress, the task list and a state of `blocked`, `all_done` or ready. It reads all context files and implements the tasks in a loop. When everything is done its hand-off is: "Review the completed work, then ask to archive this change." — [src/core/templates/workflows/apply-change.ts](https://github.com/Fission-AI/OpenSpec/blob/main/src/core/templates/workflows/apply-change.ts)
- The archive skill asks the user to confirm if any artifacts or tasks are incomplete. It runs sync (an agent-driven merge) only "if syncing was selected" and then moves the folder. — [src/core/templates/workflows/archive-change.ts](https://github.com/Fission-AI/OpenSpec/blob/main/src/core/templates/workflows/archive-change.ts)
- The CLI command `openspec archive [name] [--yes] [--skip-specs] [--no-validate]`:
  - Steps: validate → confirm → merge the deltas into `openspec/specs/` → move to `changes/archive/YYYY-MM-DD-<name>/`, rolling back on failure.
  - It merges deterministically, unlike the archive skill's agent-driven merge.
  - Without a terminal it "stops before touching anything, exits 1", so agents and CI must pass `--yes` and the change name.
  - Source: [docs/cli.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/cli.md)
- The CLI command `openspec validate [item] [--all|--changes|--specs|--archived] [--strict] [--json] [--no-interactive]`. It also checks MODIFIED requirements against the main specs. `--archived` fails when any archived change has unchecked tasks. — [docs/cli.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/cli.md)
- Other CLI commands: `init`, `update`, `list [--specs] [--json]`, `show <item> [--type change|spec] [--json]`, `view` (dashboard), `new change <kebab-name>`, `status --change <id> --json`, `instructions [artifact|apply|archive] --change <id> --json`, `templates`, `schemas`, `schema init|fork|validate|which`, `config`, and `store …` (beta, multi-repo). — [docs/cli.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/cli.md)
- The pre-1.0 "three-stage workflow" was: Stage 1 create the change (scaffold, write deltas, `openspec validate <id> --strict`, "Request approval: Do not start implementation until proposal is approved"); Stage 2 implement (read proposal, design and tasks; implement in order; tick boxes); Stage 3 archive "after deployment" with `openspec archive <change-id> --yes`. The old slash commands were `/openspec:proposal`, `/openspec:apply` and `/openspec:archive`. — [legacy agents-template.ts @ v0.16.0](https://github.com/Fission-AI/OpenSpec/blob/v0.16.0/src/core/templates/agents-template.ts), [docs/migration-guide.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/migration-guide.md)
- Version 1.0 "Replaced the rigid proposal → apply → archive sequence with flexible actions", added "Dynamic instructions" (context, rules and templates assembled by the CLI) and semantic requirement-level spec syncing, and removed `/openspec:proposal|apply|archive`. — [v1.0.0 release](https://github.com/Fission-AI/OpenSpec/releases/tag/v1.0.0)
- The README advises that OpenSpec "benefits from a clean context window. Clear your context before starting implementation". It recommends high-reasoning models ("Codex 5.5 and Opus 4.7"). — [README](https://github.com/Fission-AI/OpenSpec/blob/main/README.md)

### Inferences
- The faithful default protocol for a benchmark is **propose → (gate) → apply → (gate) → archive**, with each phase in a fresh agent session, since the skill itself forbids continuing into apply in the same response.
- For reproducibility, the deterministic CLI `openspec archive <id> --yes` is better than the archive skill, whose sync step is an LLM merge. Both are "official". v2.3 notes, though, that the skills now steer agents to the archive *skill* rather than the CLI ([v2.3.0](https://github.com/Fission-AI/OpenSpec/releases/tag/v2.3.0)).
- OpenSpec has no built-in test-first step. Tests appear only as task-level verification ("each task MUST state how to verify") and in the optional verify skill.

### Gaps
- The docs do not say whether the verify skill runs tests or only inspects code. Its documentation says it "searches codebase for implementation evidence".

---

## 3. Installed conventions (AGENTS.md / project.md, config.yaml) and agent integration

### Takeaway
Before 1.0, OpenSpec installed `openspec/AGENTS.md` (the full workflow manual), `openspec/project.md` (free-form project context) and a managed `<!-- OPENSPEC:START -->` stub block in the root `AGENTS.md` and `CLAUDE.md`. Version 1.0 removed all of those. Today it installs:
- `openspec/config.yaml`, with `schema`, `context`, per-artifact `rules` and per-operation `guidance`. Its context is injected into every planning instruction.
- Skills in `.agents/skills/openspec-*/SKILL.md`, symlinked (copied on Windows) into tool folders such as `.claude/skills/`. Since 2.1 the skills can instead be installed globally in `~/.agents/skills/` through Vercel's `skills` installer.

### Cited Findings
- The legacy root stub read: "Always open `@/openspec/AGENTS.md` when the request: Mentions planning or proposals … Introduces new capabilities, breaking changes, architecture shifts … Sounds ambiguous". — [agents-root-stub.ts @ v0.16.0](https://github.com/Fission-AI/OpenSpec/blob/v0.16.0/src/core/templates/agents-root-stub.ts)
- The legacy `openspec/AGENTS.md` checklist: search existing work; decide whether this is a new or modified capability; pick a verb-led kebab-case change-id (`add-`, `update-`, `remove-`, `refactor-`); scaffold; write deltas; `openspec validate --strict`; request approval. It said to skip a proposal for bug fixes that restore intended behaviour, typos, non-breaking dependency updates, config, and tests for existing behaviour. — [agents-template.ts @ v0.16.0](https://github.com/Fission-AI/OpenSpec/blob/v0.16.0/src/core/templates/agents-template.ts)
- The 1.0 migration removes `openspec/AGENTS.md` and the OpenSpec markers in `CLAUDE.md` and `AGENTS.md`, and keeps `project.md` for manual migration. Reason given: "The old `project.md` was passive—agents might read it, might not … The new `config.yaml` context is actively injected into every OpenSpec planning request." — [docs/migration-guide.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/migration-guide.md)
- Example `config.yaml`: `schema: spec-driven`; `context: |` (stack and conventions); `rules:` keyed by artifact (`proposal: [...]`, `specs: [...]`); `operations: apply: guidance: [...]`, `archive: guidance: [...]`. — [docs/customization.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/customization.md)
- What `init` creates in 2.x:
  - `openspec/config.yaml`, `openspec/specs/`, `openspec/changes/` and `changes/archive/`.
  - Seven skills by default: the router `openspec`, plus explore, propose, apply-change, update-change, sync-specs and archive-change.
  - With `--scope project`, the skills go to `.agents/skills/` and are linked into `.claude/skills/`.
  - "Claude Code loads OpenSpec skills from `.claude/skills/openspec-*`, which link to `.agents/skills/openspec-*`."
  - From 2.1, a new repo installs globally unless you pass `--scope project` ("use `openspec init --scope project --tools claude`").
  - Source: [docs-lab/start/setup.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs-lab/start/setup.md), [v2.1.0 release](https://github.com/Fission-AI/OpenSpec/releases/tag/v2.1.0)
- Version 2.0 installs skills in `.agents/skills/` and removes `/opsx:*` commands: "Tools that don't read this folder, like Claude Code and Kiro, get links to the same skills". It also dropped Amazon Q. — [v2.0.0 release](https://github.com/Fission-AI/OpenSpec/releases/tag/v2.0.0)
- Tool support: 30+ tools (`--tools` IDs include `claude`, `codex`, `cursor`, `gemini`, `github-copilot`, `kiro`, `opencode`, `agents`, …). Invocation syntax varies: `/openspec-<skill>`, `$openspec-<skill>` in Codex, `/skill:openspec-<skill>` in Kimi. — [docs/supported-tools.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/supported-tools.md), [README](https://github.com/Fission-AI/OpenSpec/blob/main/README.md)
- v1.6.0: "Generated skills and Claude commands can pre-approve the OpenSpec CLI, avoiding repeated confirmation prompts." — [v1.6.0 release](https://github.com/Fission-AI/OpenSpec/releases/tag/v1.6.0)
- v2.2.0 added the `/openspec` router skill, which "runs several steps in order … pausing wherever a step needs your approval". v2.3.0 added lifecycle actions: agent instructions in `config.yaml` that run before or after create, implement or archive, either `auto` or `suggest` ("not background jobs or enforced CI checks"). — [v2.2.0](https://github.com/Fission-AI/OpenSpec/releases/tag/v2.2.0), [v2.3.0](https://github.com/Fission-AI/OpenSpec/releases/tag/v2.3.0)
- Telemetry (command names and version) is on by default. Opt out with `OPENSPEC_TELEMETRY=0` or `DO_NOT_TRACK=1`. It is disabled automatically in CI. — [README](https://github.com/Fission-AI/OpenSpec/blob/main/README.md)

### Inferences
- A benchmark template should pin a version and use `--scope project`, so the skills are committed inside the repo and identical across runs. Global installs would leak machine state between runs.
- There is no OpenSpec-managed `AGENTS.md` or `CLAUDE.md` in current versions. Any always-on instructions must come from `config.yaml` `context`/`rules` or from a template-authored `CLAUDE.md`.

### Gaps
- I did not read the full SKILL.md text of every workflow; only propose, apply and archive were inspected.

---

## 4. Human gates: where they are and which can be simulated

### Takeaway
OpenSpec calls its artifact dependencies "enablers, not gates" and has no hard, tool-enforced approval step. The human checkpoints are behavioural ones, written into the skills:
1. **Clarification during propose**, for ambiguities that materially affect scope.
2. **Plan review after propose**: the skill stops and waits for a new request.
3. **Edit confirmations in update-change.**
4. **Review before archive**: apply's hand-off says "Review the completed work, then ask to archive".
5. **Archive confirmations**: sync yes/no, and confirming when tasks or artifacts are incomplete.

The CLI's own confirmation is skipped with `--yes`. All of these can be simulated with scripted replies or "auto-approve" turns.

### Cited Findings
- "Work fluidly — update any artifact anytime, no rigid phase gates." — [README](https://github.com/Fission-AI/OpenSpec/blob/main/README.md)
- "The order `proposal → specs → design → tasks` shows what becomes *possible* next, not what you're *forced* to do next … because nothing forces you forward, it's on you to keep a change focused." — [docs/overview.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/overview.md)
- The propose step stops after planning and waits for a new user request. — [propose.ts](https://github.com/Fission-AI/OpenSpec/blob/main/src/core/templates/workflows/propose.ts)
- The archive skill asks the user to confirm when artifacts or tasks are incomplete, and syncs only if the user selects it. — [archive-change.ts](https://github.com/Fission-AI/OpenSpec/blob/main/src/core/templates/workflows/archive-change.ts)
- "Archiving does not enforce these checks. If passing results are required for release, enforce that in your CI or release process." — [docs-lab/guides/review-the-plan.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs-lab/guides/review-the-plan.md)
- An independent benchmark described the gate profiles this way: "Kiro Feature Specs require approval between phases, Spec Kit has checkpoints, and OpenSpec has none" (summary of the article as fetched). — [Uvik SDD Benchmark 2026](https://uvik.net/spec-driven-development-benchmark/)
- In the legacy (pre-1.0) design the gate was explicit: "Approval gate - Do not start implementation until the proposal is reviewed and approved." — [agents-template.ts @ v0.16.0](https://github.com/Fission-AI/OpenSpec/blob/v0.16.0/src/core/templates/agents-template.ts)

### Inferences
- **Gate A (plan approval)** is the one gate that matters methodologically. To simulate it: end session 1 after propose, optionally run `openspec validate <id> --strict` as an automatic gate, then start session 2 with an approval message ("Plan approved. Implement it.").
- **Clarifying questions** in headless `claude -p` mode cannot be answered live. Options: (a) put the answers in the task prompt up front; (b) tell the agent to record assumptions in `design.md` (the skill already allows this for minor details); (c) a simulated-user agent. Pick one and use it for every methodology in the benchmark.
- **Archive confirmation** is simulated with `openspec archive <id> --yes` or by pre-answering "yes, sync specs".

### Gaps
- No official "headless/CI mode" is documented for the skills themselves, only for the CLI (`--yes`, `--json`, `--no-interactive`).

---

## 5. Version history and current state (2026)

### Takeaway
OpenSpec is current at **v2.3.0 (2026-12-02)**, with about 76.9k GitHub stars as of 2026-12-10 and an MIT licence. The project has moved through four eras:
- 0.x (2025): fixed three commands plus AGENTS.md and project.md.
- 1.0 (2026-01-26): OPSX action-based workflow, `config.yaml`, schemas, skills.
- 2.0 (2026-11-11): skills only, in `.agents/skills/`.
- 2.1 to 2.3 (Nov–Dec 2026): global skills, the router, lifecycle actions.

Stores (multi-repo planning) are in beta.

### Cited Findings
- Release dates (from the GitHub releases API): v0.4.0 2025-09-26; v0.17.0 2025-12-22; v1.0.0 2026-01-26; v1.6.0 2026-07-10; v1.17.0 2026-11-09; v2.0.0 2026-11-11; v2.1.0 2026-11-17; v2.2.0 2026-11-24; v2.3.0 2026-12-02. — [GitHub releases](https://github.com/Fission-AI/OpenSpec/releases)
- Repo description: "Spec-driven development (SDD) for AI coding assistants." 76,866 stars (GitHub API, 2026-12-10). — [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec)
- Installation: `curl -fsSL https://openspec.dev/cli/install.sh | sh`, `irm https://openspec.dev/cli/install.ps1 | iex`, `npm install -g @fission-ai/openspec@latest` (Node ≥ 22.20.0), or `brew install openspec`. — [README](https://github.com/Fission-AI/OpenSpec/blob/main/README.md)
- v1.0.0 release notes: "OpenSpec 1.0 marks the transition from experimental to stable", with 21 tools supported at the time. — [v1.0.0](https://github.com/Fission-AI/OpenSpec/releases/tag/v1.0.0)
- v1.6.0 added `/opsx:update` and archive safety ("Stale `MODIFIED` requirements stop instead of silently deleting scenarios added by an earlier archive"). — [v1.6.0](https://github.com/Fission-AI/OpenSpec/releases/tag/v1.6.0)
- Stores are "planning in a repo of its own", for cross-repo features and shared requirements, and are marked beta. — [README](https://github.com/Fission-AI/OpenSpec/blob/main/README.md)

### Inferences
- The fast release pace (about weekly) and the renamings (`/openspec:*` → `/opsx:*` → `/openspec-*`) mean any benchmark must pin the exact CLI version. Older articles may describe obsolete commands.

### Gaps
- I did not find a published deprecation or support policy for 1.x beyond "pin the 1.x release" ([upgrade-to-2](https://openspec.dev/docs/upgrade-to-2)).

---

## 6. Positioning vs. Spec Kit and Kiro, critiques, evidence of effectiveness

### Takeaway
The authors position OpenSpec as lighter and more fluid than Spec Kit, and as tool-agnostic where Kiro is an IDE tied to particular models. Thoughtworks moved it to **Trial** in Radar Vol. 35 (Nov 2026), praising its brownfield fit and its "spec-anchored" deltas. The only head-to-head quantitative evidence found is a single vendor-run benchmark (Uvik, Oct 2026). On 50 brownfield Python tickets it reports OpenSpec with the highest merge rate (84%, against 80% for Spec Kit, 82% for Kiro and 72% for no spec), but the differences fall inside its own ±10-point noise band. The main critiques: spec sprawl and the discipline needed to keep specs current, no enforced gates or test checks, and general SDD doubts (specs drift, agents follow the code over the spec).

### Cited Findings
- The authors' comparison: "vs. Spec Kit (GitHub) — Thorough but heavyweight. Rigid phase gates, lots of Markdown, Python setup. OpenSpec is lighter and lets you iterate freely." "vs. Kiro (AWS) — Powerful but you're locked into their IDE and limited to Claude models. OpenSpec works with the tools you already use." — [README](https://github.com/Fission-AI/OpenSpec/blob/main/README.md)
- The authors' own tradeoff: "for a truly trivial one-line fix, the ceremony may not pay off"; "it's on you to keep a change focused rather than letting it sprawl." — [docs/overview.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/overview.md)
- Thoughtworks Radar Vol. 35 (Nov 2026) puts OpenSpec at **Trial**, up from Assess (Apr 2026). It reports "more predictable agent output with fewer unintended changes" on brownfield code, calls the approach spec-anchored with deltas against a persistent spec, and cautions that agents generate a lot of Markdown and that maintaining the persistent spec takes discipline. The Assess blip noted the minimal "propose -> apply -> archive" flow, called it lighter than BMAD and Kiro, and advised teams to keep re-evaluating whether native agent capabilities make SDD tooling unnecessary. — [Thoughtworks Radar: OpenSpec](https://www.thoughtworks.com/radar/tools/openspec)
- Uvik SDD Benchmark (Q4 2026, published 2026-10-15) setup: 50 brownfield Python tickets from 5 client repos; claude-sonnet-5; OpenSpec, Spec Kit and the control in Claude Code; Kiro in its own IDE; 45-minute time boxes; engineers reviewed specs; blind senior review. — [Uvik](https://uvik.net/spec-driven-development-benchmark/)
- Uvik results:

  | Arm | Merged | Cost per merge | Median time | Defects per merge | Spec drift |
  |---|---|---|---|---|---|
  | OpenSpec | 42/50 | $2.71 | 36 min | 0.40 | 2.4% |
  | Spec Kit | 40/50 | $3.33 | 44 min | 0.57 | 12.5% |
  | Kiro | 41/50 | $2.35 | 41 min | 0.39 | 4.9% |
  | Control | 36/50 | $2.43 | 29 min | 0.86 | — |

  Spec-phase tokens: 105k for OpenSpec, 147k for Spec Kit, 131k for Kiro. Stated limitations: one team, Python only, one model, a different harness for Kiro, single-ticket use (living-spec value not measured), private task code, and a ±10-point noise band on merge rate. — [Uvik](https://uvik.net/spec-driven-development-benchmark/)
- The Thoughtworks "Spec-driven development" technique blip warns about lengthy spec files that are hard to review. — [Thoughtworks Radar: SDD technique](https://www.thoughtworks.com/radar/techniques/spec-driven-development) (as summarised by search results; not fetched directly)
- General SDD critiques, not specific to OpenSpec: practitioners report specs drifting "within days", with "discipline" as the only answer ([DEV Community](https://dev.to/sam_curatedmcp/spec-driven-development-renamed-an-old-problem-it-didnt-solve-it-tags-ai-productivity-347a)); agents drift toward stronger signals in the codebase, and natural-language specs are a weak synchronisation mechanism ([O'Reilly Radar](https://www.oreilly.com/radar/?p=19398)). Both are summarised from search results, not fetched in full.

### Inferences
- The Uvik numbers favour OpenSpec on overhead (fewest spec tokens, smallest specs, least drift). But it is a single study run by a vendor, with private tasks and differences inside its stated noise band, so it should be cited as suggestive only.
- The fact that OpenSpec has no enforced gates is both its selling point and the main methodological risk for a benchmark. Results depend heavily on how the harness simulates the plan-review step.

### Gaps
- I found no peer-reviewed or academic evaluation of OpenSpec specifically.
- One practitioner comparison (eacp.dev) could not be retrieved; the page served only its header.
- I found no detailed OpenSpec-specific failure reports; the critiques found are mostly about SDD in general.

---

## Template packaging notes

For a benchmark that runs OpenSpec with a headless coding agent (Claude Code).

### Pinned setup (run once per benchmark repo, before the agent starts)
1. Install a pinned CLI with `npm install -g @fission-ai/openspec@2.3.0`. This needs Node ≥ 22.20.0. Set `OPENSPEC_TELEMETRY=0` and `OPENSPEC_NO_UPDATE_CHECK=1`. ([README](https://github.com/Fission-AI/OpenSpec/blob/main/README.md), [upgrade-to-2](https://openspec.dev/docs/upgrade-to-2))
2. Initialise with `openspec init --scope project --tools claude --profile core --no-animation`. This creates:
   - `openspec/config.yaml`
   - `openspec/specs/`
   - `openspec/changes/archive/`
   - `.agents/skills/{openspec,openspec-explore,openspec-propose,openspec-apply-change,openspec-update-change,openspec-sync-specs,openspec-archive-change}/SKILL.md`
   - `.claude/skills/openspec-*`, which are links to the shared skills, or copies on Windows.

   Commit all of it. Optionally add `openspec-verify-change` through a custom profile: `openspec config profile` then `openspec update`. ([setup.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs-lab/start/setup.md))
3. Fill in `openspec/config.yaml` `context:` with the repo's stack and conventions. This is the official replacement for `project.md`. Optionally add `rules:` (for example `specs: [Use Given/When/Then]`) and `operations.apply.guidance` (for example "run the test suite after each task group"). ([customization.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/customization.md))
4. Brownfield seed: leave `openspec/specs/` empty, which is the faithful default ("specs only for what you're about to change"). Alternatively, pre-seed specs for the touched capabilities, but record that as a deviation. ([existing-projects.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/existing-projects.md))
5. Allow `Bash(openspec:*)` in `.claude/settings.json`. The skills call the CLI constantly.

### Per-task protocol (one fresh `claude -p` session per phase, per the README's context-hygiene advice)

| Step | Who | Command or prompt | Output |
|---|---|---|---|
| 0 (optional) | agent | `claude -p "/openspec-explore <ticket text>. Summarize options; do not write files."` | analysis only |
| 1 Propose | agent | `claude -p "/openspec-propose <change-id>: <ticket text>. If something is ambiguous, make the most reasonable assumption and record it under Open Questions/assumptions in design.md instead of asking."` | `openspec/changes/<id>/{proposal.md,design.md?,tasks.md,specs/<cap>/spec.md}` |
| 1b Auto-check | harness | `openspec validate <id> --strict --json --no-interactive` (on failure, loop back to step 1 with the errors) | pass/fail JSON |
| **Gate A: plan review** | human or simulated | Real human: review and edit the change folder. Simulated: auto-approve, or an LLM reviewer that may request edits via `/openspec-update-change <id> <feedback>` | approved plan |
| 2 Apply | agent (new session) | `claude -p "/openspec-apply-change <id>. The plan is approved. Implement all tasks, run tests, tick tasks.md."` | code changes, `tasks.md` all `[x]` |
| 2b Verify (optional) | agent | `claude -p "/openspec-verify-change <id>"` (expanded profile only) | CRITICAL/WARNING report |
| **Gate B: work review** | human or simulated | Simulated: the benchmark's hidden tests or acceptance check | accept or reject |
| 3 Archive | harness (deterministic) | `openspec archive <id> --yes`, then `openspec validate --specs --strict` | deltas merged into `openspec/specs/`, folder in `changes/archive/YYYY-MM-DD-<id>/` |

Alternative step 3: `claude -p "/openspec-archive-change <id>. Yes, sync the delta specs."`. This is closer to the documented 2.3 skill path, but the merge is done by the LLM. Pick one and record which.

### Human gates summary
- **Gate A (plan approval)**: the methodology's central checkpoint. The skill enforces it by stopping after propose. Simulate it by splitting sessions plus an approval prompt or an LLM reviewer.
- **Clarification questions in propose**: cannot be answered live headlessly. Pre-answer them in the prompt, or tell the agent to assume and record.
- **update-change edit confirmations**: the skill confirms every edit with the user. Headlessly, prefix the feedback with "apply all revisions without asking".
- **Archive confirmations** (sync, incomplete tasks): bypass with the CLI's `--yes` or a pre-answered prompt. CLI archive without `--yes` in a non-TTY context exits 1 ([cli.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/cli.md)).

### Fidelity notes for comparison with other SDD templates
- There is no constitution or steering file and no mandatory test-first step. Tests come only from task-level "how to verify" clauses. Do not add a TDD phase if the aim is a faithful template.
- design.md is conditional; the agent may skip it on small tickets.
- Metrics that come almost free from the CLI:
  - `openspec validate --strict --json` (spec well-formedness);
  - `openspec status --change <id> --json`;
  - `openspec instructions apply --json`, which gives task progress totals;
  - `openspec validate --archived` (fails if any archived change has unchecked tasks).
- Record the version (2.3.0), profile (`core`), skills scope (`project`), and whether archive used the CLI or the skill.
