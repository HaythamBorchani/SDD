# GitHub Spec Kit (github/spec-kit) as an SDD methodology for AI coding agents

**Version read:** Spec Kit **v1.5.0** (released 2026-12-09, latest release at time of writing) — [Releases](https://github.com/github/spec-kit/releases/tag/v1.5.0). Repository files were read from a clone of `main` at commit `b10918f` (2026-12-10/11, "fix: link implementation plans to their feature spec (#5806)"). Unless marked "older behaviour", everything below describes this state. Repo-relative paths below are under `https://github.com/github/spec-kit/blob/main/`.

Abbreviations for frequent sources:
- [README] = https://github.com/github/spec-kit/blob/main/README.md
- [SDD-MD] = https://github.com/github/spec-kit/blob/main/spec-driven.md
- [REF] = https://github.github.io/spec-kit/reference/agentic-sdd.html (source: `docs/reference/agentic-sdd.md`)
- [QS] = https://github.github.io/spec-kit/quickstart.html (source: `docs/quickstart.md`)
- [HIST] = https://github.github.io/spec-kit/overview/history.html (source: `docs/overview/history.md`)
- [CL] = https://github.com/github/spec-kit/blob/main/CHANGELOG.md
- Command prompt files: `https://github.com/github/spec-kit/blob/main/templates/commands/<name>.md`
- Artifact templates: `https://github.com/github/spec-kit/blob/main/templates/<name>-template.md`

---

## 1. Philosophy and stated principles

### Takeaway
Spec Kit treats the specification as the primary artifact and code as its "last-mile" expression ("code serves specifications"). A project **constitution** holds non-negotiable principles that every later phase is checked against. Templates are deliberately used to constrain LLM behaviour: no implementation detail in specs, explicit uncertainty markers, checklists and constitutional gates. The 2026 framing is broader. The README now presents Spec Kit as "an open source toolkit that gives AI coding agents structured processes", with SDD as one of several processes.

### Cited Findings
- "The Power Inversion": "Spec-Driven Development (SDD) inverts this power structure. Specifications don't serve code—code serves specifications. The Product Requirements Document (PRD) isn't a guide for implementation; it's the source that generates implementation." — [SDD-MD](https://github.com/github/spec-kit/blob/main/spec-driven.md)
- "The specification becomes the primary artifact. Code becomes its expression ... In this new world, maintaining software means evolving specifications ... The **lingua franca** of development moves to a higher level, and code is the last-mile approach." — [SDD-MD](https://github.com/github/spec-kit/blob/main/spec-driven.md)
- "Debugging means fixing specifications and their implementation plans that generate incorrect code." — [SDD-MD](https://github.com/github/spec-kit/blob/main/spec-driven.md)
- Six stated core principles: **Specifications as the Lingua Franca**, **Executable Specifications** ("precise, complete, and unambiguous enough to generate working systems"), **Continuous Refinement** ("Consistency validation happens continuously, not as a one-time gate"), **Research-Driven Context**, **Bidirectional Feedback** ("Production reality informs specification evolution"), **Branching for Exploration** ("Generate multiple implementation approaches from the same specification"). — [SDD-MD](https://github.com/github/spec-kit/blob/main/spec-driven.md)
- Template-driven quality. spec-driven.md lists seven ways the templates "constrain LLMs for better outcomes": (1) preventing premature implementation details, (2) forcing explicit uncertainty markers, (3) structured thinking through checklists, (4) constitutional compliance through gates, (5) hierarchical detail management, (6) test-first thinking, (7) preventing speculative features. It concludes: "The templates transform the LLM from a creative writer into a disciplined specification engineer". — [SDD-MD](https://github.com/github/spec-kit/blob/main/spec-driven.md)
- The constitution as described in spec-driven.md has "nine articles". Article I is Library-First ("Every feature in Specify MUST begin its existence as a standalone library"), Article II is the CLI Interface Mandate, and Article III is the Test-First Imperative: "NON-NEGOTIABLE: All implementation MUST follow strict Test-Driven Development. No implementation code shall be written before: 1. Unit tests are written 2. Tests are validated and approved by the user 3. Tests are confirmed to FAIL (Red phase)". Articles IV–VI are now "intentionally defined by each project's constitution rather than prescribed by Spec Kit". VII is Simplicity ("Maximum 3 projects for initial implementation"), VIII is Anti-Abstraction ("Use framework features directly rather than wrapping them") and IX is Integration-First Testing. — [SDD-MD](https://github.com/github/spec-kit/blob/main/spec-driven.md)
- "The constitution's power lies in its immutability ... Consistency Across LLMs: Different AI models produce architecturally compatible code". Amendments require "Explicit documentation of the rationale for change; Review and approval by project maintainers; Backwards compatibility assessment". — [SDD-MD](https://github.com/github/spec-kit/blob/main/spec-driven.md)
- The shipped constitution template does **not** contain the nine articles. It has five placeholder principles (`[PRINCIPLE_1_NAME]` …), with the articles shown only as commented examples ("Example: I. Library-First", "III. Test-First (NON-NEGOTIABLE)"). It also has two free sections and a Governance section with `**Version** | **Ratified** | **Last Amended**`. — [constitution-template.md](https://github.com/github/spec-kit/blob/main/templates/constitution-template.md)
- Enduring themes per the official history page: "Intent comes before implementation", "Artifacts should be durable", "The process should be agent-independent", "The method should adapt to the work", "The community shapes the kit". — [HIST](https://github.github.io/spec-kit/overview/history.html)
- Current README tagline: "Build with a spec, fix a bug, or assess an idea — with your coding agent." SDD "ships in core; bug fixing and assessment are bundled extensions". — [README](https://github.com/github/spec-kit/blob/main/README.md)
- GitHub launch post (Den Delimarsky, 2025-09-02): specs are "the shared source of truth". "Crucially, your role isn't just to steer. It's to verify." "The AI generates the artifacts; you ensure they're right." — [GitHub Blog](https://github.blog/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/)
- Quickstart "Key Principles": "Be explicit about what you're building and why; Don't focus on tech stack during specification phase; Iterate and refine your specifications before implementation; Validate requirements and plans before coding begins; Let the coding agent handle the implementation details." — [QS](https://github.github.io/spec-kit/quickstart.html)

### Inferences
- The rhetoric of spec-driven.md (specs "generate" code, regeneration on pivots) is closer to "spec-as-source". The tooling actually produces per-feature spec folders that are not regenerated into code automatically. Böckeler classifies it as "spec-first" (see §7).
- spec-driven.md still describes "Phase -1: Pre-Implementation Gates" (Simplicity, Anti-Abstraction, Integration-First) inside the plan template. The current `plan-template.md` has only a generic "Constitution Check" gate ("GATE: Must pass before Phase 0 research. Re-check after Phase 1 design. [Gates determined based on constitution file]") — [plan-template.md](https://github.com/github/spec-kit/blob/main/templates/plan-template.md). The philosophy document lags the templates, so a faithful benchmark should follow the **templates/commands**, not spec-driven.md, where they differ.

### Gaps
- spec-driven.md is undated in its current form. I could not tell which version of the nine-article text matches which release.

---

## 2. Exact workflow, in order: every command, its inputs, outputs, files and templates

### Takeaway
The current canonical sequence is `/speckit.constitution → /speckit.specify → /speckit.clarify → /speckit.plan → /speckit.checklist → /speckit.tasks → /speckit.analyze → /speckit.implement → /speckit.converge`. Constitution runs once per project and the rest run per feature. Only specify→plan→tasks→implement(→converge) are the "shorter path". clarify, checklist and analyze are optional quality gates. implement↔converge loops until "Converged". Each command is a Markdown prompt file (`templates/commands/*.md`) that calls a helper script (bash, PowerShell or Python) to resolve paths and templates and returns JSON to the agent.

### Cited Findings

**Overall ordering and invocation syntax**
- "The commands are designed to run in order, but only `/speckit.specify` is strictly required before `/speckit.plan`. The clarify, checklist, and analyze commands are quality gates you add for anything with meaningful ambiguity." — [REF](https://github.github.io/spec-kit/reference/agentic-sdd.html)
- Shorter path: specify, plan, tasks, implement, converge. Full path ("for production features"): constitution (once per project), specify, clarify, plan, checklist, tasks, analyze, implement, converge. — [QS](https://github.github.io/spec-kit/quickstart.html)
- Invocation syntax varies by agent. The docs write `/speckit.*`, but "GitHub Copilot's default skills mode uses `/speckit-*`; some other agents use `$speckit-*` (e.g. Codex, ZCode) or `/skill:speckit-*` (e.g. Kimi)". — [REF](https://github.github.io/spec-kit/reference/agentic-sdd.html)
- Commands are run "in your agent's chat, not your terminal, one at a time, reviewing each result before continuing". "Repeat implement and converge until convergence reports `Converged`." — [README](https://github.com/github/spec-kit/blob/main/README.md)
- Each command file has YAML front-matter with `description`, optional `handoffs` (suggested next command, e.g. specify → "Build Technical Plan"/"Clarify Spec Requirements") and `scripts` (`sh`/`ps`/`py` variants). Each also contains "Pre-Execution Checks" and "Mandatory Post-Execution Hooks" sections, which read `.specify/extensions.yml` for `before_<cmd>`/`after_<cmd>` hooks, and a "Done When" checklist. — [specify.md](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)

**0. `specify init` (terminal, once)** — see §5.

**1. `/speckit.constitution`**
- Input: principles as free text arguments. Example: "/speckit.constitution Create principles focused on code quality, testing standards, user experience consistency, and performance requirements." — [REF](https://github.github.io/spec-kit/reference/agentic-sdd.html)
- Script: `resolve-template.sh constitution-template --json`. Output: overwrites `.specify/memory/constitution.md` only. — [constitution.md](https://github.com/github/spec-kit/blob/main/templates/commands/constitution.md)
- Rules:
  - Replace every `[ALL_CAPS_IDENTIFIER]` placeholder.
  - Bump the semantic version: "MAJOR: Backward incompatible governance/principle removals or redefinitions. MINOR: New principle/section added ... PATCH: Clarifications, wording".
  - Prepend a "Sync Impact Report" as an HTML comment.
  - Dates in ISO format.
  - Principles must be "declarative, testable, and free of vague language".
  - Unknown values become `TODO(<FIELD_NAME>)`.
  - Output a suggested commit message.
  - A "Scope Guard" forbids executing feature or implementation requests in the input. These are listed as deferred "Next Actions". — [constitution.md](https://github.com/github/spec-kit/blob/main/templates/commands/constitution.md)
- Older behaviour: the command previously also propagated changes into dependent templates. Now "Dependent templates and commands read the constitution at runtime and are not modified here". The reference page still says it "keeps dependent templates in sync". — [constitution.md](https://github.com/github/spec-kit/blob/main/templates/commands/constitution.md); [REF](https://github.github.io/spec-kit/reference/agentic-sdd.html)

**2. `/speckit.specify`**
- Input: a natural-language feature description, focused on "**what** and **why** ... not the tech stack". — [REF](https://github.github.io/spec-kit/reference/agentic-sdd.html)
- Steps from [specify.md](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md):
  1. Generate a 2–4 word short name, e.g. "user-auth".
  2. Branch creation is optional, through the `before_specify` hook of the git extension.
  3. Create `specs/<prefix>-<short-name>/`. The prefix is `NNN` (next 3-digit number, "sequential", the default) or `YYYYMMDD-HHMMSS` ("timestamp") per `.specify/init-options.json` `feature_numbering`.
  4. Write the resolved `spec-template` to `spec.md`.
  5. Persist `{"feature_directory": "specs/003-user-auth"}` to `.specify/feature.json`.
  6. "Load `/memory/constitution.md`".
  7. Fill the template.
- Uncertainty rule: "Make informed guesses ... Only mark with [NEEDS CLARIFICATION: specific question] if: the choice significantly impacts feature scope or user experience; multiple reasonable interpretations exist ...; no reasonable default exists. **LIMIT: Maximum 3 [NEEDS CLARIFICATION] markers total**. Prioritize clarifications by impact: scope > security/privacy > user experience > technical details". — [specify.md](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)
- Self-validation: the command creates `checklists/requirements.md` (Specification Quality Checklist) with 16 items. Examples: "No implementation details (languages, frameworks, APIs)", "No [NEEDS CLARIFICATION] markers remain", "Success criteria are technology-agnostic". It re-validates "until all items pass (max 3 iterations)". — [specify.md](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)
- **Human interaction inside specify:** if markers remain, it presents up to 3 questions (Q1–Q3), each with a table of options A/B/C/Custom, and "**Your choice**: _[Wait for user response]_ ... Present all questions together before waiting for responses". It then replaces the markers with the answers. — [specify.md](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)
- "You must only create one feature per `/speckit.specify` invocation". "The spec directory name and the git branch name are independent". — [specify.md](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)

**3. `/speckit.clarify` (optional gate; "formerly `/quizme`")**
- Input: an optional focus area. Script: `check-prerequisites.sh --json --paths-only`. — [clarify.md](https://github.com/github/spec-kit/blob/main/templates/commands/clarify.md); [REF](https://github.github.io/spec-kit/reference/agentic-sdd.html)
- Scans the spec against a fixed taxonomy and marks each category Clear/Partial/Missing. Categories: Functional Scope & Behavior; Domain & Data Model; Interaction & UX Flow; Non-Functional Quality Attributes; Integration & External Dependencies; Edge Cases & Failure Handling; Constraints & Tradeoffs; Terminology & Consistency; Completion Signals; Misc/Placeholders. — [clarify.md](https://github.com/github/spec-kit/blob/main/templates/commands/clarify.md)
- Questioning rules — "Maximum of 5 total questions across the whole session":
  - Each answer is multiple choice (2–5 options) or "<=5 words".
  - "Present EXACTLY ONE question at a time".
  - Each multiple-choice question has a `**Recommended:** Option [X] - <reasoning>` line and an options table, plus the text "You can reply with the option letter ..., accept the recommendation by saying "yes" or "recommended"".
  - Questions are prioritised by "(Impact * Uncertainty)". — [clarify.md](https://github.com/github/spec-kit/blob/main/templates/commands/clarify.md)
- Output:
  - After *each* answer it adds `## Clarifications` / `### Session YYYY-MM-DD` / `- Q: <question> → A: <final answer>` to `spec.md` and patches the relevant section (FRs, stories, data model, success criteria, edge cases). It saves after each integration.
  - It re-validates `checklists/requirements.md`.
  - It reports a coverage table (Resolved/Deferred/Clear/Outstanding).
  - "If the user explicitly states they are skipping clarification ... you may proceed, but must warn that downstream rework risk increases." — [clarify.md](https://github.com/github/spec-kit/blob/main/templates/commands/clarify.md)

**4. `/speckit.plan`**
- Input: tech stack, architecture and constraints as arguments. Example: "Use .NET Aspire with Postgres ...". — [REF](https://github.github.io/spec-kit/reference/agentic-sdd.html)
- Script: `setup-plan.sh --json`, which returns FEATURE_SPEC, IMPL_PLAN, FEATURE_DIR, BRANCH and copies `plan-template.md` into the feature dir.
- Steps:
  1. Fill Technical Context, marking unknowns "NEEDS CLARIFICATION".
  2. Fill the Constitution Check: "Evaluate gates (ERROR if violations unjustified)".
  3. **Phase 0:** `research.md`, which must "resolve all NEEDS CLARIFICATION", with each item as "Decision / Rationale / Alternatives considered". It can "dispatch research agents".
  4. **Phase 1:** `data-model.md` (entities, fields, relationships, validation rules, state transitions), `contracts/` ("Skip if project is purely internal") and `quickstart.md` ("runnable validation scenarios that prove the feature works end-to-end"; "Do not include full implementation code").
  5. Re-evaluate the Constitution Check.
- "Command ends after Phase 1 design". "ERROR on gate failures or unresolved clarifications." — [plan.md](https://github.com/github/spec-kit/blob/main/templates/commands/plan.md)
- Older behaviour: plan used to run `update-agent-context.sh` to write tech-stack info into CLAUDE.md / copilot-instructions. That moved to an opt-in `agent-context` extension ("feat: make agent-context extension a full opt-in (#3097)", v0.12.x, June 2026). "Spec Kit itself never touches your agent context file." — [CL](https://github.com/github/spec-kit/blob/main/CHANGELOG.md); [agent-context README](https://github.com/github/spec-kit/blob/main/extensions/agent-context/README.md)

**5. `/speckit.checklist` (optional gate)**
- Concept: "Unit Tests for English". Checklists test whether requirements are "complete, clear, unambiguous, and consistent", and are "NOT for verification/testing" of code. Examples of the wrong kind: "❌ NOT 'Verify the button clicks correctly'". — [checklist.md](https://github.com/github/spec-kit/blob/main/templates/commands/checklist.md)
- Interaction: it asks up to three dynamic clarifying questions (Q1–Q3), plus up to two follow-ups. — [checklist.md](https://github.com/github/spec-kit/blob/main/templates/commands/checklist.md)
- Output: `checklists/<domain>.md` (e.g. `ux.md`, `security.md`), with items `CHK001…`. "≥80% of items MUST include at least one traceability reference" (`[Spec §X.Y]`, `[Gap]`, `[Ambiguity]`, `[Conflict]`, `[Assumption]`). The command "MUST NOT mark generated items `[x]`". — [checklist.md](https://github.com/github/spec-kit/blob/main/templates/commands/checklist.md); [checklist-template.md](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md)
- Custom checklists are "reviewer-owned requirements-quality review artifacts ... implementation must not silently self-approve them". — [REF](https://github.github.io/spec-kit/reference/agentic-sdd.html)
- v1.5.0: "fix: require the feature spec before generating a checklist (#5785)". — [CL](https://github.com/github/spec-kit/blob/main/CHANGELOG.md)

**6. `/speckit.tasks`**
- Inputs: plan.md and spec.md (required); data-model.md, contracts/, research.md and quickstart.md (optional); the constitution. Script: `setup-tasks.sh --json`. — [tasks.md (command)](https://github.com/github/spec-kit/blob/main/templates/commands/tasks.md)
- Output: `tasks.md`, organised in phases:
  - Phase 1 Setup
  - Phase 2 Foundational ("MUST complete before user stories")
  - Phase 3+ one phase per user story in priority order (P1, P2…)
  - Final phase: Polish & Cross-Cutting
  - Plus a Dependencies section, parallel execution examples and an "Implementation strategy section (MVP first, incremental delivery)". — [tasks.md (command)](https://github.com/github/spec-kit/blob/main/templates/commands/tasks.md)
- Strict line format: `- [ ] [TaskID] [P?] [Story?] Description with file path`. For example `- [ ] T012 [P] [US1] Create User model in src/models/user.py`. "[P] marker: Include ONLY if task is parallelizable (different files, no dependencies on incomplete tasks)". `[USn]` labels are required in story phases and forbidden in Setup, Foundational and Polish. — [tasks.md (command)](https://github.com/github/spec-kit/blob/main/templates/commands/tasks.md)
- "**Tests are OPTIONAL**: Only generate test tasks if explicitly requested in the feature specification or if user requests TDD approach." Within a story the order is "Tests (if requested) → Models → Services → Endpoints → Integration". The tasks template says test tasks are "Write these tests FIRST, ensure they FAIL before implementation". — [tasks.md (command)](https://github.com/github/spec-kit/blob/main/templates/commands/tasks.md); [tasks-template.md](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)
- Newer rule: each constrained field in data-model.md must be cited as `data-model.md` + `Entity.field` in at least one implementing task. — [tasks.md (command)](https://github.com/github/spec-kit/blob/main/templates/commands/tasks.md)
- "The tasks.md should be immediately executable - each task must be specific enough that an LLM can complete it without context beyond the feature's design documents." — [tasks.md (command)](https://github.com/github/spec-kit/blob/main/templates/commands/tasks.md)

**7. `/speckit.analyze` (optional gate)**
- "**STRICTLY READ-ONLY**: Do **not** modify any files". It analyses consistency across `spec.md`, `plan.md` and `tasks.md` (plus `data-model.md`).
- Detection passes: Duplication; Ambiguity (vague adjectives, placeholders); Underspecification; Constitution Alignment; Coverage Gaps ("Requirements with zero associated tasks", "Tasks with no mapped requirement/story"); Inconsistency (terminology drift, ordering contradictions).
- Severity levels are CRITICAL/HIGH/MEDIUM/LOW, with at most 50 findings. "Constitution conflicts are automatically CRITICAL". Output is a findings table, a coverage table and metrics (Coverage % etc.). It offers a remediation plan that the user "must explicitly approve". "If CRITICAL issues exist: Recommend resolving before /speckit.implement". — [analyze.md](https://github.com/github/spec-kit/blob/main/templates/commands/analyze.md)
- On issues, "return to the earlier step that owns them ... then re-run `/speckit.analyze` until it comes back clean". — [REF](https://github.github.io/spec-kit/reference/agentic-sdd.html)

**8. `/speckit.implement`**
- Script: `check-prerequisites.sh --json --require-tasks --include-tasks`.
- **Checklist gate:** counts checked and unchecked items in every `checklists/*.md` file. "If any checklist has unchecked items ... **STOP** and ask: 'Some checklists have unchecked items. Do you want to proceed with implementation anyway? (yes/no)' Wait for user response". "do NOT modify checklist files or markers". — [implement.md](https://github.com/github/spec-kit/blob/main/templates/commands/implement.md)
- Reads tasks.md and plan.md (required) plus data-model, contracts, research, constitution and quickstart. Creates or verifies ignore files (.gitignore, .dockerignore …). Then executes tasks: "Phase-by-phase execution ... parallel tasks [P] can run together ... Follow TDD approach ... Halt execution if any non-parallel task fails ... mark the task off as [X] in the tasks file". — [implement.md](https://github.com/github/spec-kit/blob/main/templates/commands/implement.md)
- For large features, scope each run with an argument, e.g. "Implement only the Setup and Foundational phases ... Stop before the user-story features", and "Verify each stage works before moving to the next". — [REF](https://github.github.io/spec-kit/reference/agentic-sdd.html)
- Older behaviour: constitution loading in implement was added in v0.8.6 (2026-05-06). — [CL](https://github.com/github/spec-kit/blob/main/CHANGELOG.md)

**9. `/speckit.converge` (added June 2026)**
- "Read `spec.md`, `plan.md`, and `tasks.md` as the **sole source of intent** (with the constitution as governing constraints), assess the current state of the code ... and **append each piece of remaining work as a new, traceable task**". "This is **not** a diff tool". — [converge.md](https://github.com/github/spec-kit/blob/main/templates/commands/converge.md)
- "APPEND-ONLY, NEVER REWRITE": its only write is a `## Phase N: Convergence` section. It must not modify spec or plan, renumber tasks, or touch code. "completion claims are not evidence" (it re-checks tasks already marked [X]). — [converge.md](https://github.com/github/spec-kit/blob/main/templates/commands/converge.md)
- Gap types are `missing`, `partial`, `contradicts` and `unrequested`, with severities CRITICAL to LOW. Task format: `- [ ] T042 <imperative description> per <source-ref> (<gap-type>)`, where source-ref is e.g. `FR-003`, `US1/AC2` or `Constitution II`. — [converge.md](https://github.com/github/spec-kit/blob/main/templates/commands/converge.md)
- Outcomes: "✅ Converged — the implementation satisfies the spec, plan, and tasks." (tasks.md "byte-for-byte unchanged"), or tasks appended, after which you run implement again. — [REF](https://github.github.io/spec-kit/reference/agentic-sdd.html)
- Introduced by "feat: add /speckit.converge command (#3001)" in v0.11.x (June 2026). — [CL](https://github.com/github/spec-kit/blob/main/CHANGELOG.md); [HIST](https://github.github.io/spec-kit/overview/history.html)

**Optional extension commands relevant to SDD**
- `speckit.github.taskstoissues` turns tasks.md into "dependency-ordered GitHub issues". It is in the opt-in `github` extension. — [github extension README](https://github.com/github/spec-kit/blob/main/extensions/github/README.md)
- The git extension provides `speckit.git.initialize`, `.feature`, `.validate`, `.remote` and `.commit`. Mandatory hooks are `before_constitution` (init repo) and `before_specify` (create feature branch). Optional hooks auto-commit before and after every core command. — [git extension README](https://github.com/github/spec-kit/blob/main/extensions/git/README.md)

### Inferences
- The method has a three-layer artifact flow (spec → plan + design docs → tasks), then execution and a verification loop. Each step rereads the previous files rather than relying on chat history, which makes it well suited to running each step as a fresh headless agent session.
- converge is effectively a built-in "spec-conformance reviewer", and a benchmark could use its output as a self-reported completeness metric. It is still agent-judged, though, not an independent test.

### Gaps
- No machine-checkable completion criterion exists beyond the "Done When" checklists in each prompt and converge's self-assessment. Test execution is only mandated in general terms ("Validate that tests pass").

---

## 3. Artifacts: what they look like and their template rules

### Takeaway
Each feature folder `specs/NNN-short-name/` holds:
- `spec.md`: prioritised, independently testable user stories with Given/When/Then scenarios, FR-### requirements, SC-### success criteria, Assumptions, and at most 3 `[NEEDS CLARIFICATION]` markers.
- `checklists/requirements.md`, plus optional custom checklists.
- `plan.md`, `research.md`, `data-model.md`, `contracts/` and `quickstart.md`.
- `tasks.md`: T### tasks with `[P]` and `[USn]` markers grouped by story.

The constitution lives at `.specify/memory/constitution.md`.

### Cited Findings
- **spec.md template sections** ([spec-template.md](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)):
  - Header: Feature Branch `[###-feature-name]`, Created, Status: Draft, Input: "$ARGUMENTS".
  - **User Scenarios & Testing *(mandatory)***: "User stories should be PRIORITIZED as user journeys ordered by importance. Each user story/journey must be INDEPENDENTLY TESTABLE - meaning if you implement just ONE of them, you should still have a viable MVP". Each story has the form "User Story N - [Title] (Priority: P1)", with **Why this priority**, **Independent Test** and **Acceptance Scenarios** written as "**Given** [initial state], **When** [action], **Then** [expected outcome]". This section also includes **Edge Cases**.
  - **Requirements *(mandatory)***: "**FR-001**: System MUST ...". The marker example is "System MUST authenticate users via [NEEDS CLARIFICATION: auth method not specified - email/password, SSO, OAuth?]". It also has **Key Entities** ("include if feature involves data", "without implementation").
  - **Success Criteria *(mandatory)***: "**SC-001** ... technology-agnostic and measurable".
  - **Assumptions**: "reasonable defaults chosen when the feature description did not specify certain details".
  - Clarify adds `## Clarifications` with `### Session YYYY-MM-DD`. — [clarify.md](https://github.com/github/spec-kit/blob/main/templates/commands/clarify.md)
- Spec rules: "Focus on **WHAT** users need and **WHY**. Avoid HOW to implement (no tech stack, APIs, code structure). Written for business stakeholders". "When a section doesn't apply, remove it entirely (don't leave as 'N/A')". Success criteria must be "Measurable, Technology-agnostic, User-focused, Verifiable". A bad example is "API response time is under 200ms". — [specify.md](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)
- **plan.md template sections** ([plan-template.md](https://github.com/github/spec-kit/blob/main/templates/plan-template.md)):
  - Header with Branch, Date and Spec link, then Summary.
  - **Technical Context** has these fields: Language/Version, Primary Dependencies, Storage, Testing, Target Platform, Project Type, Performance Goals, Constraints and Scale/Scope. Each field allows the value "NEEDS CLARIFICATION".
  - **Constitution Check** ("GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.").
  - **Project Structure**: a documentation tree (plan.md, research.md, data-model.md, quickstart.md, contracts/, tasks.md) and a source tree with three options (single project, web app, mobile + API), where "The delivered plan must not include Option labels".
  - **Structure Decision**.
  - **Complexity Tracking** ("Fill ONLY if Constitution Check has violations that must be justified"), a table of Violation | Why Needed | Simpler Alternative Rejected Because.
- **research.md**: per unknown, "Decision / Rationale / Alternatives considered". **data-model.md**: entities, fields, relationships, validation rules and state transitions. It is "the canonical source for field constraints". **contracts/**: interface contracts appropriate to the project type ("public APIs for libraries, command schemas for CLI tools, endpoints for web services, grammars for parsers, UI contracts"). **quickstart.md**: "runnable validation scenarios ... prerequisites, setup commands, test/run commands, and expected outcomes". — [plan.md (command)](https://github.com/github/spec-kit/blob/main/templates/commands/plan.md); [tasks.md (command)](https://github.com/github/spec-kit/blob/main/templates/commands/tasks.md)
- **tasks.md template** ([tasks-template.md](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)):
  - Header: Input, Prerequisites, "**Tests**: ... Tests are OPTIONAL".
  - Format line: `[ID] [P?] [Story] Description`, where "[P]: Can run in parallel (different files, no dependencies)".
  - Path conventions.
  - Phase 1 Setup and Phase 2 Foundational ("⚠️ CRITICAL: No user story work can begin until this phase is complete").
  - "Phase 3: User Story 1 - [Title] (Priority: P1) 🎯 MVP", with **Goal** and **Independent Test**, optional tests ("Write these tests FIRST, ensure they FAIL before implementation") and **Checkpoint** lines.
  - Polish phase, Dependencies & Execution Order, parallel examples and implementation strategy.
- **constitution.md**: see §1 (placeholders, Core Principles, two custom sections, Governance, version/ratified/amended line, and a Sync Impact Report comment). — [constitution-template.md](https://github.com/github/spec-kit/blob/main/templates/constitution-template.md); [constitution.md (command)](https://github.com/github/spec-kit/blob/main/templates/commands/constitution.md)
- **Checklist files**: title, Purpose/Created/Feature metadata, Review Ownership and Marker Semantics notes, categories with `- [ ] CHK001 ...` items, and Notes. — [checklist-template.md](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md)
- Example artifact set from spec-driven.md: `specs/003-chat-system/` with plan.md, research.md, data-model.md, contracts/, quickstart.md and tasks.md. — [SDD-MD](https://github.com/github/spec-kit/blob/main/spec-driven.md)
- Templates can be overridden through project-local overrides, presets and extensions. The command scripts compose them ("`append`, `prepend`, and `wrap` strategies"), so the agent must use the resolver output rather than copying a file. — [specify.md](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md); [README](https://github.com/github/spec-kit/blob/main/README.md)

### Inferences
- Traceability IDs (FR-###, SC-###, US#/AC#, T###, CHK###) run through every artifact. analyze and converge rely on them, so a benchmark can mine them for coverage metrics.

### Gaps
- The command files reference `/memory/constitution.md`, while the real path is `.specify/memory/constitution.md` (as the constitution command and upgrade docs state). This appears to be a long-standing path shorthand in the prompts, and I did not verify how agents resolve it in practice.

---

## 4. Human approval gates, clarification points, and what a simulated stakeholder could automate

### Takeaway
Spec Kit's gates are mostly **advisory**: "review each result before continuing". The only places where a command explicitly halts and waits for a human are:
1. Up to 3 `[NEEDS CLARIFICATION]` questions inside `/speckit.specify`.
2. Sequential questions in `/speckit.clarify` (≤5, one at a time, each with a recommended answer).
3. Questions in `/speckit.checklist` (≤3+2) and reviewer ticking of custom checklists.
4. Approval of a remediation plan in `/speckit.analyze`.
5. The yes/no prompt in `/speckit.implement` when checklists have unchecked items.
6. Optional: the constitution's TODO dates, and the Test-First article if the project adopts "tests approved by user".

The official `speckit` workflow formalises two explicit gates: review-spec and review-plan.

### Cited Findings
- "Run these skills in your agent's chat, not your terminal, one at a time, reviewing each result before continuing." — [README](https://github.com/github/spec-kit/blob/main/README.md)
- Launch post: "you don't move to the next one until the current task is fully validated". — [GitHub Blog](https://github.blog/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/)
- specify's "Your choice: _[Wait for user response]_ ... Wait for user to respond with their choices for all questions (e.g., 'Q1: A, Q2: Custom - [details], Q3: B')". — [specify.md](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)
- clarify: "Present EXACTLY ONE question at a time", with a recommended option. The user can say "yes"/"recommended". Early stop is possible ("done", "good", "no more"). — [clarify.md](https://github.com/github/spec-kit/blob/main/templates/commands/clarify.md)
- analyze: "Offer an optional remediation plan (user must explicitly approve before any follow-up editing commands would be invoked manually)". — [analyze.md](https://github.com/github/spec-kit/blob/main/templates/commands/analyze.md)
- implement: "**STOP** and ask: 'Some checklists have unchecked items. Do you want to proceed with implementation anyway? (yes/no)'". — [implement.md](https://github.com/github/spec-kit/blob/main/templates/commands/implement.md)
- Custom checklist items are marked `[x]` "only after the requirements-quality criterion has been reviewed and satisfied". These are "reviewer-owned". — [REF](https://github.github.io/spec-kit/reference/agentic-sdd.html)
- The official workflow `workflows/speckit/workflow.yml` ("Full SDD Cycle", v1.0.2) runs specify → **gate `review-spec`** ("Review the generated spec before planning.", options approve/reject, `on_reject: abort`) → plan → **gate `review-plan`** → tasks → implement. Gate verdicts can be pre-supplied as inputs (`speckit_review_spec_verdict`, `speckit_review_plan_verdict`), which require CLI ≥0.15.1. clarify, checklist, analyze and converge are not in this workflow. — [workflow.yml](https://github.com/github/spec-kit/blob/main/workflows/speckit/workflow.yml)
- In workflow automation, Claude Code steps are dispatched as `claude -p <prompt>` (with `--model`/`--effort` when configured). — [Claude integration doc](https://github.github.io/spec-kit/integrations/claude.html) (source `docs/integrations/claude.md`)
- For CI and agent harnesses: "add `--non-interactive` so unspecified choices use documented defaults instead of hanging on an arrow-key picker." — [QS](https://github.github.io/spec-kit/quickstart.html)

### Inferences
- **Steps a simulated stakeholder could automate:**
  - Answering the specify Q1–Q3 tables and the clarify questions. Both are multiple choice or ≤5 words, with a recommended default, so a stakeholder LLM holding a hidden "ground-truth brief" can answer them, or a "yes/recommended" policy can serve as a baseline.
  - The checklist Q1–Q5 answers and ticking custom checklist items.
  - Approving or rejecting analyze remediation.
  - Answering yes/no at the implement checklist gate.
  - The spec and plan review gates (approve/reject plus edit feedback).
- **Steps that are inherently human or input-dependent:** the constitution content, the feature description given to specify, and the tech-stack arguments given to plan. These are *inputs*, so in a benchmark they must be fixed per task scenario.
- Because clarify is one question per turn, a headless (`claude -p`) run needs a multi-turn driver (e.g. `--resume`/session continuation or the Agent SDK). Otherwise it must be told to accept recommendations automatically.

### Gaps
- No official guidance exists for running clarify non-interactively, e.g. an "auto-accept recommendations" flag. I found none.

---

## 5. Installation, supported agents, project layout, current version and major changes

### Takeaway
Install with `uv tool install specify-cli` (from PyPI; Python 3.11+, uv). Then run `specify init <dir> --integration claude` (or `--here --force` for an existing repo; `--non-interactive` for harnesses). The CLI writes `.specify/` (memory, scripts, templates, feature.json, init options) and agent-specific command or skill files, e.g. `.claude/skills/speckit-<command>/SKILL.md`. Current release is v1.5.0 (2026-12-09). 1.0.0 shipped 2026-08-21. There are about 45 integration docs.

### Cited Findings
- "You need Python 3.11+, uv, and a supported AI coding agent on Linux, macOS, or Windows. The PowerShell scripts, the default on Windows, require PowerShell 7+." `uv tool install specify-cli` then `specify init my-project --integration copilot`. — [README](https://github.com/github/spec-kit/blob/main/README.md)
- Script variants: "Bash (`.sh`), PowerShell (`.ps1`), and Python (`.py`) ... non-interactive runs (no TTY, or `--non-interactive`) default to a shell variant for your OS. Pass `--script sh|ps|py`". — [QS](https://github.github.io/spec-kit/quickstart.html)
- Harness example: `specify init --here --force --non-interactive --integration claude`. Scripts go to `.specify/scripts/bash/`, `.specify/scripts/powershell/` or `.specify/scripts/python/`. — [Installation](https://github.github.io/spec-kit/installation.html) (source `docs/installation.md`)
- v1.5.0 change: "feat: deprecate Windows PowerShell 5.1 support (#5788)". — [CL](https://github.com/github/spec-kit/blob/main/CHANGELOG.md)
- Claude Code: the integration key is `claude`. "Skills are installed as `.claude/skills/speckit-<command>/SKILL.md`. Invoke them ... `/speckit-specify`". `--integration-options="--no-model-invocation"` makes core skills user-invocable only (`disable-model-invocation: true`). Native events go through `.claude/settings.json` (disable with `--events false`). — [Claude integration doc](https://github.github.io/spec-kit/integrations/claude.html)
- Supported agents: integration docs exist for agy, alquimia, amp, auggie, bob, claude, cline, codebuddy, codex, command-code, copilot, cursor-agent, devin, docker-agent, droid, dsh, firebender, forge, gemini, generic, goose, grok, hermes, junie, kilocode, kimi, kiro-cli, lingma, mcode, muse, omp, opencode, pi, qodercli, qwen, rovodev, shai, tabnine, trae, vibe, zcode, zed, and `none`. — [Integrations index](https://github.github.io/spec-kit/integrations/index.html) (repo `docs/integrations/`). At 1.0.0 the docs "reported 38 coding-agent integrations, 157 community extensions, 33 presets, and 270+ contributors." — [HIST](https://github.github.io/spec-kit/overview/history.html)
- Active-feature tracking: "Spec Kit tracks the active feature by the feature directory recorded in `.specify/feature.json` (overridable with the `SPECIFY_FEATURE_DIRECTORY` environment variable). Commands resolve the feature from that state, **not** from the checked-out Git branch — no Git required." — [QS](https://github.github.io/spec-kit/quickstart.html)
- Project layout (as observed in repo and docs):
  - `.specify/memory/constitution.md`
  - `.specify/scripts/<variant>/` (check-prerequisites, common, create-new-feature, resolve-template, setup-plan, setup-tasks)
  - `.specify/templates/`
  - `.specify/feature.json`
  - `.specify/init-options.json` (`feature_numbering`)
  - `.specify/extensions.yml` (hooks)
  - `.specify/extensions/<ext>/`
  - `specs/NNN-name/…`
  
  — [specify.md](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md); [scripts/bash](https://github.com/github/spec-kit/tree/main/scripts/bash); [Installation](https://github.github.io/spec-kit/installation.html)
- Upgrades: `specify integration upgrade <key>`; the fallback `specify init --here --force` "preserves an existing `.specify/memory/constitution.md`". — [Upgrade guide](https://github.github.io/spec-kit/upgrade.html)
- **Timeline of major changes:**
  - 2025-08-21: initial commit by Den Delimarsky. v0.0.1–0.0.3 were released 2025-08-22. — [HIST](https://github.github.io/spec-kit/overview/history.html); [CL](https://github.com/github/spec-kit/blob/main/CHANGELOG.md)
  - Older behaviour: commands were originally `/specify`, `/plan`, `/tasks` (earlier still "/spec" → "/specify"). The `/speckit.*` namespace was in use by v0.0.59 (2025-10-10). The original public workflow was 3 commands (specify, plan, tasks) plus a constitution. — [CL](https://github.com/github/spec-kit/blob/main/CHANGELOG.md); [Böckeler](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
  - 2026-01-22: Manfred Riem became lead maintainer (community stewardship). — [HIST](https://github.github.io/spec-kit/overview/history.html)
  - Feb–Apr 2026: extension system (Feb), presets (Mar), registry-backed integrations, and the workflow engine (Apr). — [HIST](https://github.github.io/spec-kit/overview/history.html)
  - v0.8.1: plan uses `.specify/feature.json` instead of the git branch name. — [CL](https://github.com/github/spec-kit/blob/main/CHANGELOG.md)
  - v0.10.0 (2026-06-09): "make git extension opt-in and remove --no-git". Older behaviour: init created a git repo and `/specify` created a branch `NNN-name` by default. — [CL](https://github.com/github/spec-kit/blob/main/CHANGELOG.md)
  - v0.9.5 (2026-06-05): `bug` extension (assess → fix → test). — [HIST](https://github.github.io/spec-kit/overview/history.html)
  - June 2026: `/speckit.converge` (#3001, v0.11.x). The agent-context update became an opt-in extension (v0.12.x). — [CL](https://github.com/github/spec-kit/blob/main/CHANGELOG.md)
  - v0.13.0 (2026-07-17): `assess` extension (intake → research → define → shape → decide). — [HIST](https://github.github.io/spec-kit/overview/history.html)
  - Aug 2026: "Copilot initialization switched to skills by default". 1.0.0 was released 2026-08-21 and described as "now just a number". — [HIST](https://github.github.io/spec-kit/overview/history.html)
  - Sep–Nov 2026: `specify artifact` inspection, an experimental MCP server (read-only), catalog-installed adapters, and workflow composition. — [HIST](https://github.github.io/spec-kit/overview/history.html)
  - Release cadence: many patch releases (1.4.3 on 2026-11-19 through 1.5.0 on 2026-12-09). — [Releases](https://github.com/github/spec-kit/releases)

### Inferences
- With releases every few days and frequent prompt edits, a benchmark must **pin a version**, e.g. `uv tool install specify-cli==1.5.0` or `uvx --from git+https://github.com/github/spec-kit.git@v1.5.0`. That install form is shown in the upgrade docs. — [Upgrade guide](https://github.github.io/spec-kit/upgrade.html)

### Gaps
- I did not verify the exact PyPI pin syntax for every version. I also did not enumerate the complete `.claude/` file list produced by `specify init` (I did not run init).

---

## 6. Greenfield vs brownfield; one feature vs many

### Takeaway
Spec Kit claims three modes: greenfield (0→1), creative exploration (parallel implementations) and brownfield (iterative enhancement). It is organised **one feature per spec folder**: each `/speckit.specify` creates a new numbered folder `specs/NNN-name/` and sets it as active. Git branches per feature are optional (git extension). Brownfield adoption is "init in place, write a constitution from existing rules, specify a bounded change". It is not "re-spec the whole system".

### Cited Findings
- "0-to-1 Development ('Greenfield')", "Creative Exploration", "Iterative Enhancement ('Brownfield')"; "All three moved from durable planning artifacts into implementation: Specify → Plan → Tasks → Implement". — [HIST](https://github.github.io/spec-kit/overview/history.html)
- The launch post lists greenfield, "Feature work in existing systems" and legacy modernization. It notes that for feature work "advanced context engineering practices might be needed". — [GitHub Blog](https://github.blog/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/)
- Brownfield guide: `specify init --here --force --integration <key>`. "Do not invent standards merely to fill the constitution template". "Do not make 'document the entire existing system' your first feature". "The new `spec.md` defines the change you intend to make, not a retroactive specification of every existing behavior." — [Existing projects](https://github.github.io/spec-kit/how-to/existing-projects.html)
- "Create a constitution once per project and repeat the remaining steps for each feature." — [README](https://github.com/github/spec-kit/blob/main/README.md)
- Numbering: `NNN` (next 3-digit) by default, or a timestamp. "You must only create one feature per `/speckit.specify` invocation". — [specify.md](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)
- Git extension: "Feature branch creation with sequential (`001-feature-name`) or timestamp ... numbering", via the mandatory `before_specify` hook. — [git extension README](https://github.com/github/spec-kit/blob/main/extensions/git/README.md)
- Switching features: "To point commands at a different feature, update `.specify/feature.json` (or set `SPECIFY_FEATURE_DIRECTORY`)." `git checkout` alone does not change it. — [QS](https://github.github.io/spec-kit/quickstart.html)
- Further how-to guides exist for complex features, evolving specs, monorepos, persisting specs and "spec of specs" (docs/how-to/). — [How-to index](https://github.github.io/spec-kit/how-to/index.html)

### Inferences
- There is no built-in product-level roadmap or backlog artifact. Multi-feature ordering is left to the human (or to the opt-in `assess` extension for idea intake). Each feature's spec is a change-scoped document, which supports Böckeler's "spec-first, not spec-anchored" reading.

### Gaps
- I did not read the "evolving-specs" and "complex-features" how-tos in full. They may describe spec-update practices for later changes to the same feature.

---

## 7. Limitations, critiques and published evidence

### Takeaway
Independent reviews consistently report **verbosity, heavy review burden and slowness** relative to iterative prompting. Spec Kit fits medium or large feature work better than small tickets, bugs or refactors. Empirical evidence is thin:
- One practitioner benchmark from a services firm, with a disclosed commercial interest: spec arms incl. Spec Kit had higher merge rates than a no-spec control (80% vs 72%, within ±10pp noise between spec arms) at higher cost and time.
- One case study (Scott Logic): Spec Kit was about 4–7× slower with no quality gain.
- An ESEM 2026 paper that I could not read in full, reported by a search summary as finding no support for spec artifacts reducing defects.

### Cited Findings
- **Maintainers' own open issues (2025):** "Reading walls of text can be tedious", plus open questions about managing many Markdown files. — [GitHub Blog](https://github.blog/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/)
- **Böckeler (Thoughtworks), martinfowler.com, 2025-10-15**, "Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl":
  - Workflow is Constitution → Specify → Plan → Tasks. It is "the most customizable" of the three tools.
  - One spec produced eight files. They were repetitive and tedious to review, and she would rather "review code than all these markdown files".
  - For a 3–5 point feature it felt like "overkill".
  - The agent ignored or duplicated existing classes and over-applied constitution articles.
  - It is unclear when to stay functional versus technical.
  - The branch-per-spec model means spec-kit is "spec-first only, not spec-anchored over time".
  
  — [martinfowler.com](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- **Colin Eberhardt (Scott Logic), 2025-11-26**, "Putting Spec Kit Through Its Paces: Radical Idea or Reinvented Waterfall?":
  - Setup: Copilot + Claude Sonnet 4.5, rebuilding a feature of a SvelteKit app in two increments.
  - Agent time: Spec Kit 33m30 + 23m30 vs 8m for regular prompting.
  - Output: 2,577 + 2,262 lines of Markdown vs ~1,000 lines of code.
  - Review time: ~3.5 h + ~2 h vs about 24 minutes.
  - Quality: still one bug.
  - Quotes: "Spec Kit drags you right back into the past!" and "I don't consider it a viable process, at least not in its purest form ... the fastest path is still iterative prompting and review". He acknowledges it may suit non-coders or product owners better.
  
  — [Scott Logic blog](https://blog.scottlogic.com/2025/11/26/putting-spec-kit-through-its-paces-radical-idea-or-reinvented-waterfall.html)
- **Uvik Software SDD Benchmark 2026** (Paul Francis; main run 2026-10-15, updated 2026-12-02):
  - Setup: 50 brownfield Python tickets, claude-sonnet-5. Spec Kit v1.0 ran in Claude Code with constitution once per repo, then specify, clarify, plan, tasks, analyze, implement per ticket. Each ticket had 45-minute human time boxes for spec and build, with the engineer answering questions. Reviews were blind senior reviews.
  - Spec Kit results: merge rate 80% (40/50), $3.33 per merged ticket, 44 min median, 18 min spec overhead, 132-line specs, 12.5% spec drift, 0.57 defects per merged ticket.
  - Other arms: Kiro 82%, BMAD 82%, OpenSpec 84%, no-spec control 72% / $2.43 / 29 min / 0.86 defects. The noise band is ±10pp.
  - Spec Kit tokens: spec phase median 147k, build phase 286k.
  - Spec arms helped most on feature and data-pipeline tickets touching ≥3 files, and little on bugs, refactors and tests.
  - Limitations: one team, Python only, one model, single-ticket use only. The vendor sells services, which it discloses.
  
  — [Uvik benchmark](https://uvik.net/blog/spec-driven-development-benchmark/)
- **ESEM 2026 (LIPIcs vol. 394, paper 84)** tested five hypotheses: specifications reduce defects, reduce rework, spec quality reduces defects, spec quality reduces rework, specifications constrain AI scope. A search-engine summary states that none was supported and that "no vendor has published empirical evidence". I could not extract the PDF text to verify this or to see whether Spec Kit artifacts were specifically studied. — [Dagstuhl PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol394-esem2026/LIPIcs.ESEM.2026.84/LIPIcs.ESEM.2026.84.pdf) (unverified beyond section headings)
- Other reports surfaced but not read in full (lower weight):
  - EPAM brownfield report: Spec Kit "demands both human oversight and upfront effort" and won't deliver full end-to-end automation. — [EPAM](https://www.epam.com/insights/ai/blogs/using-spec-kit-for-brownfield-codebase)
  - A Medium single-author comparison found Spec Kit used about 2× the tokens of OpenSpec. — [Medium](https://medium.com/it-chronicles/is-your-safe-choice-burning-your-budget-1cfddf8782e4)
  - Thoughtworks blog on the "return to waterfall" debate. — [Thoughtworks](https://www.thoughtworks.com/insights/blog/agile-engineering-practices/spec-driven-development-unpacking-2025-new-engineering-practices)
- Maintainer-side mitigations visible in the current version:
  - A "Shorter path" that skips clarify, checklist and analyze.
  - Staged `/speckit.implement` "to avoid overwhelming the agent's context".
  - Opt-in git and agent-context behaviours.
  - The `--no-model-invocation` option to cut skill-listing context cost in Claude Code.
  
  — [QS](https://github.github.io/spec-kit/quickstart.html); [REF](https://github.github.io/spec-kit/reference/agentic-sdd.html); [Claude integration doc](https://github.github.io/spec-kit/integrations/claude.html)

### Inferences
- Most critiques (Böckeler, Eberhardt) were made against the 2025 versions, before clarify/analyze/converge matured and before 1.0. They concern the method's inherent document volume, which current templates have not reduced. The spec template is still long and the plan produces 4–5 extra artifacts.
- For a benchmark, expected signatures are high Markdown volume, high token cost in the spec phase, and benefit concentrated on multi-file features.

### Gaps
- I found no maintainer-published effectiveness data. The full text of the ESEM 2026 paper is unverified.

---

## Template packaging notes (for a headless Claude Code benchmark)

**Goal:** reproduce the v1.5.0 SDD process faithfully, with human gates replaced by a simulated stakeholder where the method expects a human.

### A. Install and scaffold (pinned)
1. `uv tool install specify-cli==1.5.0`. Alternatively use `uvx --from git+https://github.com/github/spec-kit.git@v1.5.0 specify ...`. — [Upgrade guide](https://github.github.io/spec-kit/upgrade.html)
2. In the task repo:
   - `specify init --here --force --non-interactive --integration claude --script sh`. Use `--script py` on Windows without PowerShell 7.
   - Consider `--integration-options="--no-model-invocation"` so the agent cannot invoke skills on its own and every phase is driven explicitly.
   - Do **not** add the `git`, `agent-context` or `github` extensions unless the benchmark wants branch-per-feature and auto-commit. Note in the template whether they are on. Faithful-to-default means off.
3. Resulting files to keep under version control in the template:
   - `.specify/memory/constitution.md` (unfilled template until step B1)
   - `.specify/templates/{spec,plan,tasks,checklist,constitution}-template.md`
   - `.specify/scripts/bash/*.sh`
   - `.specify/init-options.json`
   - `.claude/skills/speckit-{constitution,specify,clarify,plan,checklist,tasks,analyze,implement,converge}/SKILL.md`
   - `.claude/settings.json` (events)
   
   Snapshot these after init rather than regenerating per run.

### B. Phase script (one `claude -p` session per phase, or one resumable session)
Arguments in `<>` come from the benchmark scenario.

| # | Prompt to Claude Code | Reads | Writes | Gate / stakeholder |
|---|---|---|---|---|
| B1 | `/speckit-constitution <project principles from scenario>` | constitution template, repo docs | `.specify/memory/constitution.md` | Once per project. Principles are a scenario input. A human gate is optional (review the Sync Impact Report). |
| B2 | `/speckit-specify <feature description from scenario>` | spec-template, constitution | `specs/001-<name>/spec.md`, `checklists/requirements.md`, `.specify/feature.json` | **Stakeholder answers Q1–Q3** (`Q1: A, Q2: Custom - ..., Q3: B`) if markers remain. **Gate G1: spec review** (approve / request edits), matching `review-spec` in the official workflow. |
| B3 | `/speckit-clarify [focus]` (full path) | spec.md, constitution | spec.md `## Clarifications`, requirements checklist | **Stakeholder answers ≤5 sequential questions.** This needs multi-turn (`claude -p --resume <session>` per answer or Agent SDK). Baseline policy: reply "recommended". |
| B4 | `/speckit-plan <tech stack/architecture from scenario>` | spec.md, constitution, plan-template | plan.md, research.md, data-model.md, contracts/, quickstart.md | **Gate G2: plan review** (approve/reject), matching `review-plan` in the official workflow. |
| B5 | `/speckit-checklist [domain]` (full path) | spec, plan, tasks if present | `checklists/<domain>.md` (CHK###, unchecked) | Stakeholder answers ≤3(+2) questions. **The reviewer, not the implementer, ticks items `[x]`.** A simulated reviewer must do this, or implement will stop at its gate. |
| B6 | `/speckit-tasks` | plan, spec, data-model, contracts, research, quickstart | tasks.md | None. Optional human review. |
| B7 | `/speckit-analyze` (full path) | spec, plan, tasks, data-model, constitution | none (report only) | If CRITICAL findings: stakeholder approves remediation, then re-run the owning command (specify/clarify/plan/tasks) and repeat analyze until clean. |
| B8 | `/speckit-implement [optional phase scope]` | tasks, plan, design docs, constitution, checklists | code, tasks.md `[X]` | **Checklist gate:** if any unchecked → "proceed? (yes/no)". The stakeholder answers. For large features, pass scope per phase and validate between runs. |
| B9 | `/speckit-converge` | spec, plan, tasks, constitution, code | appends `## Phase N: Convergence` to tasks.md, or nothing | Loop B8→B9 until "✅ Converged". Set a max-iterations cap (the method defines none). |

- The **shorter path** (official) is B1, B2, B4, B6, B8, B9. The **full path** is B1–B9. A benchmark should declare which path it runs. The official automated workflow (`specify workflow run speckit` with `workflows/speckit/workflow.yml`) covers only specify → gate → plan → gate → tasks → implement and omits converge, clarify, analyze and checklist. — [workflow.yml](https://github.com/github/spec-kit/blob/main/workflows/speckit/workflow.yml); [QS](https://github.github.io/spec-kit/quickstart.html)
- Multiple features: each new `/speckit-specify` creates `specs/00N-...` and repoints `.specify/feature.json`. To revisit an older feature, rewrite feature.json or set `SPECIFY_FEATURE_DIRECTORY`. — [QS](https://github.github.io/spec-kit/quickstart.html)

### C. Human gates, summarised (where the method expects a person)
1. Constitution content (input) and review.
2. specify Q1–Q3 answers plus spec review (G1).
3. clarify answers (≤5).
4. Tech-stack arguments to plan (input) plus plan review (G2).
5. checklist answers and reviewer ticking of CHK items.
6. analyze remediation approval.
7. implement checklist yes/no.
8. Per-phase validation between scoped implement runs.
9. Final review/PR after Converged.

Items 2, 3, 5, 6 and 7 are well suited to a simulated stakeholder because the questions are structured (multiple choice or ≤5 words, with a recommended default). Items 1 and 4 should be fixed scenario inputs, and items 2/G1, 4/G2 and 9 need an LLM judge or human reviewer with an approve/reject rubric.

### D. Fidelity cautions
- Use the installed skill prompts as-is. Do not paraphrase them. They encode the limits (3 markers, 5 questions, 50 findings, the append-only converge).
- spec-driven.md's nine articles and "Phase -1 gates" are **not** in the shipped templates. A faithful template starts from the placeholder constitution and lets `/speckit-constitution` fill it from the scenario's principles.
- Tests are generated only "if explicitly requested in the feature specification or if user requests TDD". If the benchmark wants tests, the scenario's constitution or feature description must request them. That choice changes the outcome and should be held constant across methodologies.
- Record metrics the method naturally exposes:
  - number of Markdown lines and files under `specs/`
  - `[NEEDS CLARIFICATION]` count
  - questions asked
  - analyze coverage % and CRITICAL count
  - T### count and `[P]` ratio
  - converge iterations and findings by gap type
  
  Critiques centre on Markdown volume and review time (Böckeler, Eberhardt), so these are key comparison axes.
