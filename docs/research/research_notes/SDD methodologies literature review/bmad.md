# BMAD Method (BMad Method, bmad-code-org/BMAD-METHOD) as a spec-driven development methodology

Research date: 2026-12-10. Primary source: the repository itself, read from a shallow clone of `main` at commit `5b9138e` (2026-12-06), plus the `v6.0.0` tag and the `V6.12` branch for history. GitHub links below point to `main` unless a tag is named. The docs site `docs.bmad-method.org` is built from the repo's `docs/` folder, so `docs/x/y.md` on GitHub is the same page as `https://docs.bmad-method.org/x/y/`.

**Headline caveat for the report writer:** the method changed a lot on **2026-11-29 (v7.0.0)**. Most descriptions online (and the "Analyst → PM → Architect → SM → Dev → QA, PRD + architecture + sharded docs + story files" picture) describe **v4/v6**. v7 is a "ground-up rebuild on the open Agent Skills format". It replaces the four-phase pipeline, the three tracks and the Scrum Master with four non-sequential "activities", a fractal **ticket tree** (Program/Initiative/Epic/Story) owned by a new Product Owner agent (Sofia), and a single build skill (`bmad-build`) that sizes itself. Both versions are described below. A benchmark has to choose one; see "Template packaging notes".

---

## 1. Current version, release history, installation, IDEs, project layout

### Takeaway
The current release is **v7.2.1 (2026-12-07 on GitHub; CHANGELOG dates it 2026-12-06)**. v7.0.0 shipped 2026-11-29. v6.0.0 stable shipped 2026-02-17, and the legacy line is frozen at v6.12.x on a `V6.12` branch. v7 installs as Agent Skills (`npx bmad-method install -m method -t claude-code -y`), then runs `bmad setup` inside the agent, which writes `_bmad/`. Artifacts go to `_bmad-output/`.

### Cited Findings
- Release list: v7.2.1 (2026-12-07), v7.2.0 (2026-12-04), v7.1.0 (2026-11-30), v7.0.1 and v7.0.0 (2026-11-29/30), v6.12.4 (2026-10-14), v6.12.0 (2026-09-04), v6.8.0 (2026-05-25) — [GitHub releases](https://github.com/bmad-code-org/BMAD-METHOD/releases)
- The repo had about 56.5k stars, with its last push on 2026-12-10 (GitHub API, read 2026-12-10) — [repo](https://github.com/bmad-code-org/BMAD-METHOD)
- v7.0.0 (2026-11-29): "BMad v7 is a ground-up rebuild on the open Agent Skills format. The legacy v6.12 line remains maintained for bug fixes on the `V6.12` branch (`npx bmad-method@6 install`)" — [CHANGELOG](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md)
- v6.0.0 stable ("V6 Stable Release! The End of Beta!") was published on GitHub on 2026-02-17 — [release v6.0.0](https://github.com/bmad-code-org/BMAD-METHOD/releases/tag/v6.0.0); [CHANGELOG](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md)
- v6.0.0-alpha.0 is dated "September 28, 2025": "Complete scale-adaptive rewrite supporting projects from small enhancements to massive undertakings". Version 5.0.0 was skipped "due to NPX registry issues" — [CHANGELOG](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md)
- Prerequisites for v7: an AI coding tool that supports skills (Claude Code, Codex, Cursor…), `uv`, Node.js 22+ with npm, and Git — [README](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/README.md)
- Install commands: interactive `npx bmad-method`, or headless `npx bmad-method install -m method -t claude-code -y`. The Skills CLI alternative is `npx skills add bmad-code-org/BMAD-METHOD/skills/core-tools --skill '*'` followed by `.../skills/method --skill '*'`. Core Tools (the `bmad` agent) is always required, and `method` adds the software-delivery agents — [README](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/README.md); [install-bmad.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/install-bmad.md)
- Installer flags: the headless CI install supports `-d`, `-m`, `-t`, `-y`, plus `update` and `status` subcommands. The installer is maintained in `bmad-code-org/bmad-installer` — [CHANGELOG v7.0.0](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md)
- Native plugin path for Claude Code: `/plugin marketplace add bmad-code-org/bmad-plugins`, then `/plugin install bmad-core-tools@bmad` and `/plugin install bmad-method@bmad`. Equivalents exist for Codex, GitHub Copilot CLI, Qwen Code, Cursor and Antigravity — [README](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/README.md)
- After install, run `/bmad setup` in the agent. It "installs BMad's runtime configuration and helper scripts under `_bmad/`" and shows one summary of module settings to confirm. Planning documents and tickets go in `_bmad-output/`. It then recommends running `bmad-project-context` to set up `AGENTS.md` — [install-bmad.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/install-bmad.md)
- For Claude Code, project-scope skills install into `.claude/skills/` — [skills-and-agents.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/skills-and-agents.md)
- Configuration is layered TOML: `~/.bmad/config.toml` → `_bmad/config.toml` → `_bmad/custom/config.toml` → `_bmad/custom/config.user.toml`. This replaces the v6 YAML configs — [CHANGELOG v7.0.0](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md)
- `setup.py` accepts `--module-answers <file>` for written answers. The setup skill reference describes running it that way — [skills/core-tools/bmad/references/setup.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/core-tools/bmad/references/setup.md)
- Security scanners (Gen Agent Trust Hub, Socket, Snyk) flag some skills as Med/High risk. The flagged behaviour is intended: running `uv run` Python scripts from `_bmad/scripts/`, customization activation steps, and reading third-party text — [install-bmad.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/install-bmad.md)
- Optional modules: Toolsmith (replaces BMad Builder), Founder, Creative (replaces Creative Intelligence Suite), Test Architect (TEA, "Murat"), BMad Loop (a deterministic unattended-epic orchestrator installed via `uv tool install`), and Game Dev Studio (still v6.12) — [README](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/README.md)
- v6.0.0 layout: `_bmad/` holds config. `_bmad-output/planning-artifacts/` holds `PRD.md`, `architecture.md` and `epics/`. `_bmad-output/implementation-artifacts/sprint-status.yaml` tracks the sprint, and `project-context.md` is optional. v6 required Node.js 20+ and was installed with `npx bmad-method install` — [v6.0.0 getting-started.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/v6.0.0/docs/tutorials/getting-started.md)

### Major changes v4 → v6 → v7
- **v6 (alpha from Sep 2025, stable Feb 2026):** a "scale-adaptive" rewrite. It initially had 5 complexity levels (Level 0–4); alpha.5 (2025-11-04) "Simplified from 5 levels to 3 intuitive preference-driven tracks". alpha.4 added "Quick Spec Flow: Intelligent Level 0-1 planning", "Universal Shard-Doc", and "Intent-Driven Planning: PRD and Product Brief transformed from template-filling to conversation" — [CHANGELOG](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md)
- v6 also moved epic and story creation **after** architecture ("Epics and stories are now created *after* architecture") — [v6.0.0 getting-started.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/v6.0.0/docs/tutorials/getting-started.md)
- **v7 (2026-11-29):** the main breaking changes are below — [CHANGELOG v7.0.0](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md)
  - `bmad-help` becomes `bmad`, `bmad-quick-dev` becomes `bmad-build`, and `bmad-dev-auto` becomes `bmad-build-auto`.
  - Sofia replaces the planning skills `bmad-spec`, `bmad-sprint-planning`, `bmad-create-epics-and-stories`, `bmad-correct-course`, `bmad-sprint-status` and `bmad-check-implementation-readiness`.
  - The standalone `bmad-prd`, `bmad-product-brief`, `bmad-ux` and `bmad-architecture` skills are absorbed into the agents through `bmad-facilitate`.
  - The ticket tree replaces `epics.md`, `sprint-status.yaml` and `stories.yaml`.
  - Web bundles and translated docs are removed.
  - Review "depth levers" (`none`/`quick`/`thorough`/`auto`) replace `review_layers`.
- **v4:** the changelog has entries for v4.0.0 through v4.43.0 — [CHANGELOG](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md). GitHub shows the v4.0.0 *release object* published 2025-09-28 — [release v4.0.0](https://github.com/bmad-code-org/BMAD-METHOD/releases/tag/v4.0.0). That is the same day as v6-alpha.0, so it is probably a retroactive release object rather than v4's real ship date.

### Inferences
- Any comparison paper must state which BMAD it tested. "BMAD v6 (classic phases/tracks)" and "BMAD v7 (ticket tree + bmad-build)" are different workflows. v6.12 is still installable with `npx bmad-method@6 install`.
- v7 has a scriptable install path (`-y`, `-m`, `-t`), so it suits a headless benchmark better than v6.

### Gaps
- I could not confirm the real ship date of v4.0.0 from a primary source. The changelog entry has no date and the GitHub release date looks retroactive.
- I did not confirm whether `bmad setup` can run fully unattended from a prompt alone, rather than through `setup.py --module-answers`. The docs describe it as a confirm-a-summary step.

---

## 2. Lifecycle and agent personas: who produces what

### Takeaway
**v6 (classic):** four phases run in order — 1 Analysis (optional), 2 Planning, 3 Solutioning, 4 Implementation. Each phase has named agents and fixed output documents, and each step runs in a fresh chat.
**v7 (current):** four "activities" — Clarify, Plan, Build and verify, Learn and adjust. The docs say they are "not a sequence": you start wherever your inputs are. Six specialist agents (Mary, John, Sofia, Sally, Winston, Amelia) are coordinated by a front-door `bmad` "Chief of Staff" agent.

### Cited Findings — v7 (current)
- The four activities, with the question each answers, what it ends with, and the agents involved — [how-bmad-works.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/how-bmad-works.md):
  - **Clarify** — "why build it, is it worth it?" Ends with "a clear intent: what should be true, what must not change, and what is out of scope". Mary (`bmad-agent-analyst`) does briefs, business cases and PRFAQs, plus `bmad-brainstorming`, `bmad-deep-recon`, `bmad-ingest` and `bmad-forge-idea`.
  - **Plan** — ends with "requirements in the ticket, any shared UX or technical decisions, and stories ready to build". Agents: John (PM), Sofia (PO), Sally (UX) and Winston (Architect).
  - **Build and verify** — ends with "reviewed, tested, committed code that a person has marked done". Amelia (`bmad-agent-dev`) uses `bmad-build`, `bmad-build-auto`, `bmad-code-review`, `bmad-walkthrough` and `bmad-qa-generate-e2e-tests`.
  - **Learn and adjust** — Amelia runs `bmad-retrospective`, then Sofia validates and closes the epic or replans.
- "The activities are not a sequence. A small fix starts at Build and verify, a rough idea at Clarify, and a change mid-flight at Learn and adjust" — [how-bmad-works.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/how-bmad-works.md)
- Roles — [how-bmad-works.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/how-bmad-works.md):
  - **Mary, Business Analyst:** "explores rough ideas, researches markets, competitors, or your own codebase, and writes briefs, business cases, and PRFAQs".
  - **John, PM:** "from tightening a small idea or scoping a prototype to writing a full PRD or launch plan".
  - **Sofia, Product Owner:** "turns ideas, notes, or PRDs into clear requirements and ordered stories, tracks what is ready next, and replans when scope shifts".
  - **Sally, UX Designer:** screens, flows and brand.
  - **Winston, System Architect:** "settles shared technical rules… plans migrations, reviews security, and audits repos for AI coding agent readiness".
  - **Amelia, Developer:** "builds changes interactively or unattended, runs independent code reviews… adds end-to-end tests, and runs epic retrospectives".
- Template catalogue per agent — [CHANGELOG v7.0.0](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md):
  - Mary/John: `brief`, `prfaq`, `brd`, `business-case`, `prd-program`, `prd` (a thin initiative PRD with `INV-N` invariants and `OKRs`), `prd-epic` (numbered `E0X-FR-xx` requirements), `prototype-plan`, `srs`, `launch` and others.
  - Winston has 12 templates, including `arch-enterprise`, `arch-spine`, `arch-epic`, `solution-design`, `api-design`, `decision-record` and `security-review`.
  - Sally has 8 templates, including `ux-system`, `ux-epic`, `ux-quick`, `ux-audit` and `DESIGN.md`/`EXPERIENCE.md` companions.
- A QA/test role exists only as an optional module in v7: Test Architect (TEA), "Murat", covers "risk-based test strategy, framework setup, automation, test review, traceability, and release-gate decisions". In core, Amelia's `bmad-qa-generate-e2e-tests` generates tests — [README](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/README.md); [build-and-verify.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/build/build-and-verify.md)
- v7 has **no Scrum Master**. The v6 SM workflows (`sprint-planning`, `create-story`, `correct-course`) were absorbed into Sofia — [CHANGELOG v7.0.0](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md)
- Every planning, UX and architecture document goes through one engine, `bmad-facilitate`. It has `freeform` (default), `step-by-step` and `fast` modes, plus "headless runs" and assumption tags — [CHANGELOG v7.0.0](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md); [write-a-prd.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/plan/write-a-prd.md)

### Cited Findings — v6 (classic, still installable as v6.12)
- Phase map — [v6.0.0 workflow-map.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/v6.0.0/docs/reference/workflow-map.md):

  | Phase | Workflow | Produces |
  | --- | --- | --- |
  | 1 Analysis (optional) | `brainstorming` | `brainstorming-report.md` |
  | 1 Analysis | `research` | research findings |
  | 1 Analysis | `create-product-brief` | `product-brief.md` |
  | 2 Planning | `create-prd` | `PRD.md` (FRs/NFRs) |
  | 2 Planning | `create-ux-design` | `ux-spec.md` |
  | 3 Solutioning | `create-architecture` | `architecture.md` with ADRs |
  | 3 Solutioning | `create-epics-and-stories` | epic files with stories |
  | 3 Solutioning | `check-implementation-readiness` | "PASS/CONCERNS/FAIL decision" |
  | 4 Implementation | `sprint-planning` | `sprint-status.yaml` |
  | 4 Implementation | `create-story` | `story-[slug].md` |
  | 4 Implementation | `dev-story` | code + tests |
  | 4 Implementation | `automate` (QA) | test suite |
  | 4 Implementation | `code-review` | approved or changes requested |
  | 4 Implementation | `correct-course` | updated plan or re-routing |
  | 4 Implementation | `retrospective` | lessons learned |
- v6 agent files: `analyst`, `pm`, `architect`, `ux-designer`, `sm`, `dev`, `qa` (Quinn), `quick-flow-solo-dev` (Barry), `tech-writer` (Paige), plus core `bmad-master` — [v6.0.0 src/bmm/agents](https://github.com/bmad-code-org/BMAD-METHOD/tree/v6.0.0/src/bmm/agents)
- v6 command mapping — [v6.0.0 getting-started.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/v6.0.0/docs/tutorials/getting-started.md):
  - PM runs `/bmad-bmm-create-prd` and also `create-epics-and-stories`.
  - Architect runs `/bmad-bmm-create-architecture` and `check-implementation-readiness`.
  - SM runs `sprint-planning`, `create-story` and `retrospective`.
  - DEV runs `dev-story` and `code-review`.
  - "Each workflow should run in a fresh chat."
- v6 build cycle per story: SM `create-story` → DEV `dev-story` → DEV `code-review` (recommended). After all of an epic's stories, SM runs `retrospective` — [v6.0.0 getting-started.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/v6.0.0/docs/tutorials/getting-started.md)

### Inferences
- The classic "agile team simulation" (SM hands story files to Dev) is a v4/v6 feature. In v7 the PO writes story files at "epic inception", and the developer skill plans for itself.

### Gaps
- I did not verify the v4 persona names (for example SM "Bob", Dev "James", PO "Sarah") or v4's web-UI planning flow from a primary source in this session. The repo's v4-era docs were not read.

---

## 3. Artifacts, templates, sharding, and "story-driven context engineering"

### Takeaway
**v6:** context is built up phase by phase (PRD → architecture → epics → story). The story file is the hand-off unit. The SM's `create-story` loads the epics, PRD, architecture and UX docs and distils them into a story with ACs, tasks, Dev Notes and cited references. The dev agent then loads only that story plus `project-context.md`.
**v7:** "The Ticket Is the Spec". Each initiative or epic file is the single source of truth at its level. A "Refined Story" holds EARS requirements, invariants, a verification I/O matrix and `context:` paths. Build then writes a separate `-plan.md` holding an immutable `<intent-contract>`.

### Cited Findings
- v6 rationale: "Each document becomes context for the next phase. The PRD tells the architect what constraints matter. The architecture tells the dev agent which patterns to follow. Story files give focused, complete context for implementation. Without this structure, agents make inconsistent decisions" — [v6.0.0 workflow-map.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/v6.0.0/docs/reference/workflow-map.md)
- What each v6 workflow loads, besides `project-context.md`: `create-story` loads epics, PRD, architecture and UX; `dev-story` loads the story file; `code-review` loads architecture and the story file; `quick-dev` loads the tech-spec — [v6.0.0 workflow-map.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/v6.0.0/docs/reference/workflow-map.md)
- `project-context.md` "works like a constitution for your project". You can create it manually, or generate it with `/bmad-bmm-generate-project-context` from the architecture or the codebase — [v6.0.0 workflow-map.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/v6.0.0/docs/reference/workflow-map.md)
- v6 story template sections — [v6.0.0 create-story/template.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/v6.0.0/src/bmm/workflows/4-implementation/create-story/template.md):
  - `Status: ready-for-dev`
  - Story ("As a… I want… so that…")
  - Acceptance Criteria
  - Tasks / Subtasks, each tied to an AC
  - Dev Notes: architecture patterns and constraints, source tree components to touch, testing standards
  - Project Structure Notes
  - References: "Cite all technical details with source paths and sections, e.g. [Source: docs/<file>.md#Section]"
  - Dev Agent Record: model used, debug log, completion notes, File List
  - A `checklist.md` validates the story.
- Sharding: v6 alpha.4 added "Universal Shard-Doc: Split large markdown documents with dual-strategy loading" — [CHANGELOG](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md). In v7, `bmad-shard-pro` "assesses oversized documents, adds line-indexed TOCs, or splits verbatim into editable shards with `.source/` backup and lossless verification (replacing `bmad-shard-doc`)" — [CHANGELOG v7.0.0](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md)
- v7 ticket tree: `_bmad-output/initiative-<slug>/initiative-<slug>.md` holds the spec, next to companion folders `prd-*/`, `ux-system-*/` and `arch-spine-*/`. `tickets/tickets.toml` lists epics in build order. Each `epic-<slug>/epic-<slug>.md` has its own `tickets/` folder with `story-<slug>.md` (the refined story) and `story-<slug>-plan.md` (the build plan and status) — [how-bmad-works.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/how-bmad-works.md); [ticket-tree.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/ticket-tree.md)
- Container (epic or initiative) file sections, all written by Sofia — [ticket-tree.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/ticket-tree.md):
  - Description, Outcome, OKRs
  - Capabilities/Requirements: `CAP-N`, or atomic EARS `E0X-REQ-xx`
  - Invariants/Constraints: `INV-N`, "non-negotiable pass/fail rules"
  - "Done when": 3–6 observable checks
  - Boundaries: non-goals
  - References: companions
  - Notes: `Assumption:`, `Open question:`, dated `Decision:`, `Dropped:`
  - Frontmatter `sources:` lists upstream documents, which only Sofia re-reads; `companions:` lists downstream specs.
- "Every skill working on a ticket reads that ticket first and trusts it, so later sessions do not have to re-read raw transcripts or long background notes" — [how-bmad-works.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/how-bmad-works.md)
- v7 Refined Story template (`story-template.md`) — [story-template.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/method/bmad-agent-po/assets/story-template.md):
  - Frontmatter: `id`, `type: story`, `parent`, `covers` (parent requirement IDs), `okrs`, `invariants`, `context` (paths to DESIGN.md, arch-epic, contract.yaml…), `after`, `refined`, `hitl`, `risk`
  - Requirements: "flat atomic EARS clauses (one `shall` per item… <= 25 words, zero vague qualifiers)", including `IF … THEN` failure paths
  - Invariants & Boundaries
  - Verification table: Case/ID | Input | Expected Observable Output | Check Method, plus a one-line end-to-end `Verify:`
  - References, Notes
- `tickets.toml` entry keys: `id`, `type` (story/spike/bug), `title`, `description`, `verify`, `covers`, `after`, `hitl`, `risk`, `unknown`, `refine`, `plan_checkpoint`, `done_checkpoint` — [ticket-tree.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/ticket-tree.md)
- The build plan (`-plan.md`) frontmatter has `status`, `baseline_revision`, `route` (oneshot/full), `risk`, `review`, `context` and `deferred`. Its body has an immutable `<intent-contract>` with `## Intent` (verbatim requirement, `INV` and `OKR` traces, Problem, Approach). On full routes it adds `## Boundaries & Constraints` (Always/Never) and an `## I/O & Edge-Case Matrix` — [autonomous-loop-contract.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/autonomous-loop-contract.md)
- On the full route, "implementation runs in a clean subagent that reads only the plan and its linked UX or architecture files" — [build-a-change.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/build/build-a-change.md)
- Story sizing: "One story, one capability". Tiny horizontal tickets were "a workaround for coordinating multiple humans". A build session targets about 500 changed lines (excluding tests) in a fresh chat — [why-bmad-works-this-way.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/why-bmad-works-this-way.md)
- `tickets.py trace <dir>` checks requirement coverage, OKR mappings, `INV-N` claims, `context:` paths and plan coverage — [autonomous-loop-contract.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/autonomous-loop-contract.md)

### Inferences
- Story-driven context engineering in v7 works in two layers. Sofia's story holds the requirements and verification contract. The build's plan holds the code map, tasks and edge-case matrix. The implementer subagent sees only the plan plus `context:` files, never the raw PRD.
- v7 makes traceability machine-checkable through requirement IDs and `tickets.py trace`. That is useful for benchmark scoring of requirement coverage.

### Gaps
- I did not read the full v6 `create-story` checklist or the v4 story template. I did not read the v7 `plan-template.md` files (`skills/method/bmad-build/plan-template.md`) line by line.

---

## 4. Tracks / scale levels and how to choose

### Takeaway
- **v6 alpha** had Levels 0–4.
- **From v6.0.0-alpha.5 (Nov 2025)** there were three tracks:
  - **Quick Flow:** tech-spec only.
  - **BMad Method:** PRD + Architecture + UX.
  - **Enterprise:** adds Security and DevOps.
- **v7** drops named tracks. Sizing is by "altitude" (story → epic → initiative → program), and `bmad-build` auto-routes `oneshot` (≤100 lines, ≤5 simple files) versus `full`.

### Cited Findings
- v6 tracks, with the note "Story counts are guidance, not definitions. Choose your track based on planning needs, not story math" — [v6.0.0 getting-started.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/v6.0.0/docs/tutorials/getting-started.md):

  | Track | Best for | Documents |
  | --- | --- | --- |
  | Quick Flow | "Bug fixes, simple features, clear scope (1-15 stories)" | tech-spec only |
  | BMad Method | "Products, platforms, complex features (10-50+ stories)" | PRD + Architecture + UX |
  | Enterprise | "Compliance, multi-tenant systems (30+ stories)" | PRD + Architecture + Security + DevOps |
- Change history: "3-Track Scale System: Simplified from 5 levels to 3 intuitive preference-driven tracks" (6.0.0-alpha.5, Nov 4, 2025), and "Quick Spec Flow: Intelligent Level 0-1 planning" (alpha.4) — [CHANGELOG](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md)
- v6 Quick Flow has two commands — [v6.0.0 quick-flow.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/v6.0.0/docs/explanation/quick-flow.md):
  - `quick-spec`, run by Barry, goes Understand → Investigate → Generate → Review. It outputs `tech-spec-{slug}.md` with "ordered implementation tasks (specific file paths and actions), acceptance criteria in Given/When/Then format, testing strategy, and dependencies".
  - `quick-dev` runs in tech-spec mode or direct mode, with a self-check audit and an adversarial code review.
  - "If you start a Quick Flow and realize the scope is bigger than expected, `quick-dev` will detect this and offer to escalate."
  - Use it for bug fixes, refactors, small features and prototypes. Don't use it for new products, multi-team features, architectural decisions, or unclear requirements.
- v7 routes — [how-bmad-works.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/how-bmad-works.md):
  - An obvious, low-risk edit needs "no BMad skill needed".
  - "One clear, self-contained change or small new app" → Make a Small Change (`bmad-build`).
  - Multiple connected parts → Sofia writes an initiative or epic.
  - Team agreement needed → Plan a Feature as a Team.
  - Multiple initiatives → program.
- v7 size vs stakes: "Scope and coupling decide how many stories or epics the work needs, while stakes… decide how much planning and sign-off happens up front… High risk, unclear requirements, shared technical contracts, or multiple stakeholders pull work into planning even when the code change looks small" — [how-bmad-works.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/how-bmad-works.md)
- `bmad-build` auto-routing: "One-shot (100 lines or fewer, up to 5 simple files)… without stopping for a separate plan-approval gate". "Full (larger than 100 lines, or more than 5 non-mechanical files)" writes "a full written plan with a code map, design notes, and acceptance criteria" and waits for approval — [build-a-change.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/build/build-a-change.md)
- Sofia "sizes new work from the blast radius of the work itself rather than from team size or calendar estimates" — [why-bmad-works-this-way.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/why-bmad-works-this-way.md)
- Asking `bmad` "recommends the smallest [route] that fits" — [how-bmad-works.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/how-bmad-works.md)

### Inferences
- **v7 ≈ v6 Quick Flow** for single changes (`bmad-build` is the renamed `bmad-quick-dev`). **v7 epic route ≈ v6 BMad Method track**. Program/initiative with org sign-offs ≈ Enterprise.

### Gaps
- I found no primary doc defining the exact criteria of the original Levels 0–4. Only the changelog mentions them.

---

## 5. Human approval gates and elicitation; what can be simulated

### Takeaway
Gates are explicit and documented. v7 lists five organizational sign-offs, plus per-build gates: plan approval on the full route, intent-gap questions, story-breakdown approval (`refined: true`), and "only a human marks done". `bmad-advanced-elicitation` is an optional, on-demand critique pass. Almost all gates have documented non-interactive or orchestrator-enforced equivalents, so they can be simulated.

### Cited Findings
- The five sign-offs — [plan-inside-an-organization.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/plan/plan-inside-an-organization.md):
  1. **PRFAQ verdict** — blocks writing the PRD.
  2. **PRD validation** — blocks UX and architecture.
  3. **Shared architecture review** — blocks detailed epic requirements.
  4. **Story breakdown approval** — blocks implementation.
  5. **Retrospective verdict** — blocks the next epic or closing.
  - "Both PRFAQ and retrospective also support non-interactive mode."
- "A build always stops at `built`; only you, or a script or agent session you explicitly direct, mark a story done" — [how-bmad-works.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/how-bmad-works.md)
- Build statuses run `draft` → `ready-for-dev` → `in-progress` → `in-review` → `built`. A human marks done with `/bmad-agent-po mark story 2.1 done` — [build-and-verify.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/build/build-and-verify.md)
- On the full route, genuine intent gaps are presented "as numbered questions with concrete options" and the skill "waits for your answers". After planning, the user chooses "Approve and continue, approve and stop for a fresh chat, or review the plan first" — [build-a-change.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/build/build-a-change.md); [build-and-verify.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/build/build-and-verify.md)
- Story approval: "once you approve an epic's story breakdown, Sofia writes a full story file"; `refined: true` "once the user approves Requirements and Verification" — [how-bmad-works.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/how-bmad-works.md); [story-template.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/method/bmad-agent-po/assets/story-template.md)
- PRD `[ASSUMPTION]` tags must be confirmed one by one: "a blanket 'accept everything' leaves tags open" — [write-a-prd.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/plan/write-a-prd.md)
- v7 `bmad-advanced-elicitation` "runs in one command and returns a single tagged revision in the same turn using three independent fresh-reader pushes (48 methods in 6 directions…)". It starts "only when named" — [CHANGELOG v7.0.0](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md). It is "an independent second-pass critique that proposes a stronger revision of a draft" — [how-bmad-works.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/how-bmad-works.md)
- `bmad-party-mode` is a multi-persona discussion and supports `--non-interactive` — [run-multi-agent-discussions.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/customize/run-multi-agent-discussions.md) (path cited in [how-bmad-works.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/how-bmad-works.md); file exists on the V6.12 branch)
- In v6, `quick-spec` step 4 "Presents the full spec for your sign-off… run adversarial review, or refine with advanced elicitation", and `check-implementation-readiness` issues a PASS/CONCERNS/FAIL gate — [v6.0.0 quick-flow.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/v6.0.0/docs/explanation/quick-flow.md); [v6.0.0 workflow-map.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/v6.0.0/docs/reference/workflow-map.md)
- Unattended mode: `bmad-build-auto` runs "exactly one unattended implementation iteration per invocation". It "requires blocking subagent execution" and halts `blocked` / `no subagents` otherwise. It never marks done and never picks the next ticket — [autonomous-loop-contract.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/autonomous-loop-contract.md)
- Checkpoints in unattended mode: `plan_checkpoint` and `done_checkpoint` are "enforced by the orchestrator". "Halt after planning." in the prompt stops the run at `ready-for-dev` — [autonomous-loop-contract.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/autonomous-loop-contract.md)
- Exit states are `ready-for-dev`, `built`, `done` and `blocked`. The standard blocking reasons include `unclear intent`, `intent gap`, `plan failed ready-for-development standard`, `implementation verification failed`, and `review repair loop exceeded 5 iterations` — [autonomous-loop-contract.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/autonomous-loop-contract.md)
- `bmad-code-review` can be made non-interactive by "telling the skill not to ask questions in the prompt", or with `workflow.interactive = false` — [review-a-change.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/build/review-a-change.md); [CHANGELOG v7.0.0](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md)
- The retrospective can run "in non-interactive (headless) mode naming the epic explicitly to get an evidence-only report and verdict" — [finish-an-epic.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/learn/finish-an-epic.md)
- BMad's own eval harness runs skills headlessly by starting input with "`Run headless.`", using a headless keyword, or "supply answers in `state_prefix`" — [eval-format.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/eval-format.md)

### Inferences
- Gates that can be simulated cleanly:
  - plan approval (pre-approve in the prompt, or use `bmad-build-auto`)
  - story approval (a simulated human sets `refined: true`, or the prompt says "approve the breakdown")
  - mark-done (the orchestrator runs `tickets.py mark … done`)
  - code review and retrospective (non-interactive)
- Gates that need a scripted "human" answer file: intent-gap questions and `[ASSUMPTION]` confirmations. Faithful simulation means pre-writing answers (for example in the task prompt) or a fixed answering policy. A fixed policy changes the method's intent of "only ask what requires human judgment".

### Gaps
- I did not verify whether the planning agents (Sofia, John) have a documented headless flag. Only `bmad-facilitate` "headless runs" (changelog), the PRFAQ/retrospective non-interactive modes, and the brainstorming/ingest headless modes are documented.

---

## 6. Greenfield vs brownfield

### Takeaway
v6 had a dedicated brownfield path (`document-project`, plus `generate-project-context` / "established projects"). v7 deliberately de-emphasises documenting existing code: "most of the knowledge about your application is already in the source code". It recommends a small verified `AGENTS.md` (`bmad-project-context`) and going straight to `bmad-build`, adding specs only when multi-story work needs them.

### Cited Findings
- v7: "Modern coding agents read source code accurately, while prose descriptions of code they can already inspect create contradictions, stale copies, and wasted context" — [start-in-an-existing-codebase.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/existing-codebases/start-in-an-existing-codebase.md)
- `bmad-project-context` "writes a small, verified block of agent instructions into your repository's `AGENTS.md`". Skip it if `AGENTS.md`/`CLAUDE.md` is already maintained — [start-in-an-existing-codebase.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/existing-codebases/start-in-an-existing-codebase.md)
- "On every run, `bmad-build` inspects the repository, notes which existing patterns to reuse and which areas not to touch, and follows them" — [start-in-an-existing-codebase.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/existing-codebases/start-in-an-existing-codebase.md)
- `bmad-deep-recon` reports how the code works with file/line/commit citations. Its sub-researchers "receive only factual questions and never the feature goal" — [why-bmad-works-this-way.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/why-bmad-works-this-way.md)
- v6: "Existing projects: run `generate-project-context` to discover established patterns". The v6.0.0 docs include `how-to/established-projects.md` and `explanation/established-projects-faq.md` — [v6.0.0 workflow-map.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/v6.0.0/docs/reference/workflow-map.md); [v6.0.0 docs tree](https://github.com/bmad-code-org/BMAD-METHOD/tree/v6.0.0/docs)
- v6 alpha.5: "Brownfield Reality Check: Rewrote Phase 0 with 4 real-world scenarios" — [CHANGELOG](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md)
- Greenfield in v7: "Build Your First Change" runs `bmad-build` in an empty project. Fuller greenfield work goes Mary/John → Sofia → Amelia — [how-bmad-works.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/how-bmad-works.md)

### Gaps
- I did not read the v6 `document-project` workflow itself in this session. Its existence in v6 is from general knowledge of v6 and was not confirmed in the v6.0.0 tree listing I grepped. Treat it as unverified.

---

## 7. Limitations, critiques, evidence of effectiveness

### Takeaway
There is no controlled study or benchmark of BMAD's effectiveness. Evidence is anecdotal. Critiques focus on token cost (mostly v4/v6), ceremony and rigidity, a learning curve, agents falsely reporting completion, and the cognitive cost of thick specs. v7's redesign explicitly answers several of them: right-sizing, a one-shot route, "stories intentionally substantial", and "prose descriptions of code… create contradictions".

### Cited Findings
- Practitioner critique (A. Santos, 2026-01-10; mainly about v6) — [Limitations of BMAD Method](https://asantos2000.github.io/blog/post-3/):
  - BMAD is "excessive for small projects".
  - "50+ commands and sub-workflows as of v6" and about 6–7 personas.
  - Planning takes 6–15 minutes before any code.
  - A user reported about 230M tokens in a week on a $200/month plan.
  - A cited v6 analysis reported step files cutting per-run tokens from about 31,667 to about 8,333 (−74%).
  - Users report agents marking a broken auth system complete, and 4-hour loops.
  - Most figures are second-hand anecdotes (Reddit, blog citations), not measured by the author.
- INNOQ (Roman Stranghöner, 2026-04-08) — [Hidden costs of spec-driven development](https://www.innoq.com/en/blog/2026/04/versteckte-kosten-spec-driven-development/):
  - Frameworks like BMAD "shine in the thinking phase".
  - Party-mode insights "remain inside the AI session".
  - "Short stories balloon into 1,000-line specs". The example was a 1,070-line story with 19 ACs; the post does not say it was BMAD-generated.
  - "More spec isn't automatically the more reasonable form of risk management."
  - All of this is subjective experience with no metrics.
- The vendor's own trade-off statement: "Coding directly in plan mode can feel faster for the first ten minutes, because it skips independent review… For a throwaway prototype or trivial edit, skip `bmad-build` or ask for the one-shot route" — [build-a-change.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/build/build-a-change.md)
- The vendor's positioning: "Not heavy ceremony, and not a loose bag of prompts — Small changes go straight to `bmad-build` in one step" — [README](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/README.md)
- `bmad-build-auto` needs subagents. Builds expect a clean git tree on a branch matching the epic — [autonomous-loop-contract.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/autonomous-loop-contract.md); [install-bmad.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/install-bmad.md)
- Search turned up only blogs, Medium and LinkedIn commentary, with no controlled comparison against Spec Kit or OpenSpec (web search, 2026-12-10; e.g. [asantos2000 overview](https://asantos2000.github.io/blog/post-2/), [codemyspec](https://codemyspec.com/blog/bmad-method-explained))

### Inferences
- The token-cost critiques mostly predate v7 and may not transfer. v7 changes the cost profile in four ways: a one-shot route, no per-story SM pass, an implementer that reads only the plan, and parallel review subagents. Review subagents (quick lenses by default, "three independent fresh readers" for elicitation) add their own cost. A benchmark should measure cost rather than inherit these numbers.

### Gaps
- No primary or peer-reviewed evidence of effectiveness was found. I did not find any official BMAD benchmark results; `bmad-eval` exists to evaluate skills, but I found no published method-level outcome data.
- I did not review Brian Madison's (BMad Code) videos.

---

## Template packaging notes

Goal: reproduce BMAD faithfully with headless Claude Code (`claude -p`) on small benchmark tasks.

### Version choice
- **Recommended: v7.2.1 (pin it).** It is current, its install is scriptable, and it has a documented machine contract for unattended builds (`bmad-build-auto`). Record the tag in results.
- Optional second arm: **v6.12.x "classic"** (`npx bmad-method@6 install`) if the benchmark wants the widely cited PRD → architecture → epics → SM story → dev flow. Do not mix the two.

### Files and commands (v7)
1. Preconditions in the task repo: `git init` with a clean tree on a branch (for example `epic/<slug>` or `bench/<task>`). Node 22+, `uv`, and Claude Code with subagents enabled (required by `bmad-build-auto`).
2. Install, pinned:
   - `npx skills add bmad-code-org/BMAD-METHOD/skills/core-tools#v7.2.1 --skill '*'`
   - `npx skills add bmad-code-org/BMAD-METHOD/skills/method#v7.2.1 --skill '*'`
   - Pin syntax from [install-bmad.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/install-bmad.md). Alternatively `npx bmad-method install -m method -t claude-code -y`, which may not pin.
   - Skills land in `.claude/skills/`. Snapshot that folder into the template so runs are reproducible offline.
3. Setup: `claude -p "/bmad setup — accept all proposed defaults; do not take the tour"`. Then commit `_bmad/` (keep `_bmad/render/` gitignored, as setup does).
   - Safer for reproducibility: run setup once while building the template, commit the resulting `_bmad/` and `_bmad-output/` skeleton, and ship that state.
   - Optional: `/bmad-project-context` to create a verified `AGENTS.md`. For brownfield tasks, this is BMAD's sanctioned "context" step.
4. Config to fix in `_bmad/custom/config.toml` via `bmad-customize`:
   - review depth (`workflow.review`, default `quick` for builds)
   - build route (`workflow.route`: `auto`/`oneshot`/`full`)
   - `workflow.interactive = false` for code review
   - Key names come from the [CHANGELOG v7.0.0](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md). Check the skill's `customize.toml` before relying on them.

### Which track fits small benchmark tasks
- **Single self-contained task (typical benchmark item):** the "Make a Small Change" route. Hand the task to `bmad-build`, which auto-routes oneshot (≤100 lines) or full. This is the BMAD-sanctioned path, so forcing PRD/architecture on a small task would be *less* faithful.
  - Headless prompt option A: `claude -p "/bmad-build <task text>. Non-interactive benchmark run: no human is available. If a product choice is needed, choose the most conservative option consistent with the task and record it as an Assumption in the plan. Approve the plan and continue."`
  - Option B, closer to the documented unattended contract: `claude -p "/bmad-build-auto <path to intent file containing the task>"`. It accepts "Intent file path" or "Free-form change request" — [autonomous-loop-contract.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/autonomous-loop-contract.md). It halts `blocked` on `unclear intent` or `intent gap` instead of guessing; score that as a distinct outcome.
  - Outputs to collect: `_bmad-output/plan-<slug>.md` (status, route, risk, `<intent-contract>`, `## Auto Run Result`), the local git commit, and test results.
- **Multi-feature task (epic-sized):** use the spec-heavy arm:
  1. `/bmad-agent-po` (Sofia) writes a standalone epic plus refined stories from the task text.
  2. A simulated human approves the breakdown (`refined: true`).
  3. Loop `/bmad-build-auto ticket <epic>.<n>` over `tickets.py next` until none are ready.
  4. The orchestrator marks done via `tickets.py mark`.
  5. Optional: `/bmad-retrospective` non-interactive.
  - Use the BMad Loop module only if you want BMAD's own orchestrator ([README](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/README.md)).
- **Classic-arm equivalent (v6.12):**
  - Quick Flow: `/bmad-bmm-quick-spec` then `/bmad-bmm-quick-dev tech-spec-<slug>.md`, each in a fresh session.
  - Full track: `create-prd` → `create-architecture` → `create-epics-and-stories` → `check-implementation-readiness` → `sprint-planning` → per story `create-story` → `dev-story` → `code-review`, each in a fresh `claude -p` session — [v6.0.0 getting-started.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/v6.0.0/docs/tutorials/getting-started.md).
  - v6 workflows are highly interactive (menus, elicitation), so headless runs need a scripted answer policy. That is a fidelity risk.

### Where human gates occur (and how to simulate)

| Gate | Where | Simulation |
| --- | --- | --- |
| Setup settings confirmation | `/bmad setup` | Pre-bake `_bmad/` in the template |
| Intent-gap questions | `bmad-build` full route, plan step | Pre-supply answers in the prompt; or `bmad-build-auto` (halts `blocked: intent gap`) |
| Plan approval | `bmad-build` full route (draft → ready-for-dev) | "Approve the plan and continue" in the prompt; `bmad-build-auto` has no gate unless "Halt after planning." |
| Story breakdown approval (`refined: true`) | Sofia, epic inception | Simulated-human step or prompt says "approve"; this is org sign-off #4 |
| PRFAQ / PRD validation / architecture review | Org sign-offs #1–3 | Skip for small tasks (not needed on the small-change route); otherwise pre-approve |
| Mark done | Human only (`/bmad-agent-po mark story X done` or `tickets.py mark`) | Orchestrator marks done after the benchmark's hidden tests pass, or leaves `built` |
| Retrospective verdict | Org sign-off #5 | Non-interactive mode |
| Advanced elicitation / party mode | Optional, only when named | Off by default; turn on only as an ablation |

### Fidelity notes
- Each BMAD step expects a **fresh chat**, so use a separate `claude -p` invocation per skill.
- BMAD expects a **clean git tree** and makes **local commits**; it never pushes.
- Log cost per invocation. Review subagents and the full route's implementer subagent add tokens.
- Do not inject spec IDs or BMAD paths into the code under test. BMAD itself keeps requirement IDs in tickets and plans, not in code.
