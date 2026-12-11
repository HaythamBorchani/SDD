METHOD = {
    "order": 2,
    "id": "kiro",
    "short": "Kiro",
    "name": "Kiro Feature Specs (reproduced)",
    "tagline": "Requirements in EARS, a design, a criterion-cited task list — and an explicit human gate after each file.",
    "version": "kiro.dev docs snapshot 2026-12-10 (CLI 3.10.1, IDE ≥1.4.215)",
    "origin": "AWS Kiro IDE/CLI (preview 2025-07-14, GA 2025-11-17). Proprietary tool; the method is reproduced from public docs and community prompt extractions.",
    "source_url": "[kiro.dev/docs/specs](https://kiro.dev/docs/specs/)",
    "cluster": "ceremonial",
    "level": "Spec-first (specs used per task, synced manually).",
    "status": "Benchmark arm 2 — a labelled reproduction of the Requirements-First Feature Spec for Claude Code.",
    "summary": (
        "Kiro turns one prompt into three files written in order: `requirements.md` (user stories with numbered EARS acceptance "
        "criteria), `design.md` (architecture, components, data models, error handling, testing strategy) and `tasks.md` (a "
        "two-level checklist of coding tasks, each citing the criteria it covers). The human approves each file before the next "
        "is written, then tasks run one at a time with a review after each. Persistent **steering** files and event-driven **hooks** "
        "surround the spec layer. Because the benchmark fixes Claude Code, this arm reproduces the method, not the Kiro agent."
    ),
    "philosophy": [
        "Make prompt assumptions explicit: requirements come first, written as testable EARS behaviours (`WHEN … THE SYSTEM SHALL …`).",
        "Three layers: **steering** (`product.md`, `tech.md`, `structure.md`, always included), **specs** (per feature, gated), **hooks** (event-driven guardrails).",
        "Each phase builds on an approved predecessor; tasks are incremental, test-driven and end with wiring (“no orphaned code”).",
        "Correctness evidence through property-based tests derived from EARS criteria (IDE-only; “evidence of correctness, not proof”).",
        "Variants for the job: Requirements-First, Design-First, Bugfix Spec, and a gate-free Quick Spec.",
    ],
    "quote": {"text": "Do the requirements look good? If so, we can move on to the design.", "source": "Gate wording from community-extracted Kiro spec prompt (unverified against current Kiro)"},
    "when_to_use": [
        "Features whose behaviour can be stated as event/condition → response rules.",
        "Teams that want an explicit approval between requirements, design and tasks.",
        "Overkill for small bugs: Böckeler saw one bug become 4 user stories with 16 acceptance criteria. Use Bugfix or Quick Spec there.",
    ],
    "steps": [
        {"name": "Steering", "command": ".kiro/steering/*.md", "does": "Product, tech and structure context written once and included in every interaction.", "outputs": "`product.md`, `tech.md`, `structure.md`", "gate": ""},
        {"name": "Requirements", "command": "spec-requirements", "does": "User stories with numbered EARS acceptance criteria and edge cases, drafted without asking first.", "outputs": "`requirements.md`", "gate": "“Do the requirements look good?”"},
        {"name": "Analyze requirements (optional)", "command": "analyze-requirements", "does": "Finds inconsistencies, ambiguous terms, conflicts, unstated assumptions and missing edge cases; asks questions citing requirement IDs.", "outputs": "Questions, updated requirements", "gate": "Answer questions"},
        {"name": "Design", "command": "spec-design", "does": "Overview, architecture (Mermaid), components and interfaces, data models, error handling, testing strategy.", "outputs": "`design.md`", "gate": "“Does the design look good?”"},
        {"name": "Tasks", "command": "spec-tasks", "does": "Two-level checklist of coding-only tasks, each ending `_Requirements: X.Y_`; optional tasks marked.", "outputs": "`tasks.md`", "gate": "“Do the tasks look good?”"},
        {"name": "Execute one task", "command": "spec-execute <id>", "does": "Implements exactly one task, verifies it against its requirements, ticks it, stops.", "outputs": "Code + ticked task", "gate": "Review each task"},
        {"name": "Sync (when specs change)", "command": "spec-sync", "does": "Edit upstream, regenerate downstream files, add new tasks, mark finished ones.", "outputs": "Updated design/tasks", "gate": ""},
    ],
    "artifacts": [
        {"path": ".kiro/steering/product.md · tech.md · structure.md", "what": "Persistent project context; inclusion modes always, fileMatch, manual, auto."},
        {"path": ".kiro/specs/<feature>/requirements.md", "what": "Numbered requirements, each “As a … I want … so that …” with numbered EARS acceptance criteria."},
        {"path": ".kiro/specs/<feature>/design.md", "what": "Overview, Architecture, Components and Interfaces, Data Models, Error Handling, Testing Strategy."},
        {"path": ".kiro/specs/<feature>/tasks.md", "what": "Checkbox tasks (max two levels), coding only, each citing `_Requirements: 1.1_`."},
        {"path": ".kiro/specs/<bug>/bugfix.md", "what": "Bugfix variant: Current / Expected / Unchanged behaviour (`… SHALL CONTINUE TO …`)."},
        {"path": ".kiro/hooks/*.json", "what": "Event hooks (file save, pre/post tool use, Stop); not reproduced in the benchmark."},
    ],
    "example": {
        "title": "requirements.md and tasks.md excerpts",
        "lang": "markdown",
        "code": """
### Requirement 1
**User Story:** As a user, I want to give tasks a due date, so that I can see what is late.

#### Acceptance Criteria
1. WHEN the user adds a task with `--due 2026-12-24` THE SYSTEM SHALL store that due date.
2. WHEN the user runs `todo list --overdue` THE SYSTEM SHALL show only tasks whose due date is before today.
3. IF the due date is not a valid calendar date THEN THE SYSTEM SHALL reject the task with an error message.

# tasks.md
- [ ] 1. Add due date to the task model
  - [ ] 1.1 Write failing tests for storing and validating due dates
    - _Requirements: 1.1, 1.3_
  - [ ] 1.2 Implement the due_date field and validation
    - _Requirements: 1.1, 1.3_
- [ ] 2. Wire the --overdue filter into the list command
  - _Requirements: 1.2_
""",
    },
    "manual": [
        "Write the three steering files once: what the product is, the stack, the folder structure.",
        "Ask for requirements for one feature; edit until every criterion is an EARS rule you could test.",
        "Optionally run an analysis pass for ambiguity and conflicts; answer its questions.",
        "Approve the requirements, then ask for the design; check feasibility, data models and error handling.",
        "Approve the design, then ask for tasks; mark optional ones and check every criterion is cited by a task.",
        "Run tasks one at a time, reviewing the diff after each.",
        "When something changes, edit the upstream file first and regenerate the downstream ones.",
    ],
    "gates": [
        {"gate": "Requirements approval", "sim": "Approve when every criterion is testable against the hidden brief; one revision round per missing fact."},
        {"gate": "Analyze requirements questions (if run)", "sim": "Answer from the hidden brief; “not specified” otherwise."},
        {"gate": "Design approval", "sim": "Approve unless it contradicts the brief or the shared stack facts."},
        {"gate": "Tasks approval", "sim": "Approve when every acceptance criterion is cited (checked by a harness script)."},
        {"gate": "Per-task review", "sim": "Auto-continue after each task; log one intervention per task."},
    ],
    "headless": {
        "install": [
            "# No Kiro install: the arm ships template-authored files",
            "# Alternative ready-made implementation: gotalab/cc-sdd v3.1.0 (adds its own steps; label as Kiro-like)",
        ],
        "template": [
            "`CLAUDE.md` importing `@.kiro/steering/product.md`, `tech.md`, `structure.md` (stands in for `inclusion: always`).",
            "Templates for `requirements.md`, `design.md`, `tasks.md`, `bugfix.md`.",
            "One Claude Code command per phase: `spec-requirements`, `analyze-requirements`, `spec-design`, `spec-tasks`, `spec-execute`, `spec-sync`, plus `quick-spec`.",
            "A harness script checking that every acceptance criterion is cited by at least one task.",
            "README marking every element taken from the community prompt as “community-documented, unverified against current Kiro”.",
        ],
        "run": [
            "`claude -p \"/spec-requirements <task brief>\"` → simulated approval.",
            "`/spec-design` in a fresh session → simulated approval.",
            "`/spec-tasks` → criterion-coverage check → simulated approval.",
            "Loop `/spec-execute <next task>` in fresh sessions until all required tasks are ticked or the cap.",
            "Score with hidden tests.",
        ],
        "caps": [
            "Requirements-First variant only (Quick Spec is the gate ablation).",
            "Task loop capped at the number of tasks + 3 retries.",
            "Property-based tests imitated with Hypothesis / fast-check only when the tasks call for them.",
        ],
        "deviations": [
            "Not Kiro's agent or system prompt: a reproduction of the documented method in Claude Code.",
            "Design sections, `_Requirements:_` syntax and gate wording come from a 2025 community prompt extraction.",
            "Review comment UI, Sync Files button, parallel task waves and IDE-integrated property testing are not reproduced.",
        ],
    },
    "strengths": [
        "EARS gives testable, uniform acceptance criteria.",
        "Three explicit gates make assumptions visible early.",
        "Task-to-criterion citations give lightweight traceability.",
        "Official gate-free variant (Quick Spec) makes a clean ablation.",
    ],
    "weaknesses": [
        "Verbose; heavy for small changes.",
        "Kiro publishes no complete templates; full formats rely on unofficial prompt copies.",
        "Spec sync is a manual procedure despite “stay synced” launch claims.",
        "Benchmark arm cannot be the real Kiro agent.",
    ],
    "evidence": [
        "Uvik benchmark (vendor-run): Kiro in its own IDE merged 41/50 (82%) vs 72% control, $2.35 per merge, 0.39 defects per merge, 4.9% drift — not like-for-like with Claude Code arms.",
        "Böckeler (martinfowler.com): “a sledgehammer to crack a nut” for a small bug; specs used once per task rather than maintained.",
        "No independent quantitative evidence found; Kiro's own claims are qualitative.",
    ],
    "hypothesis": "Fewer hidden-test failures from explicit EARS criteria on feature tasks; higher cost and turn count than the baselines; little benefit on small fixes.",
    "axes": {
        "Lifetime / authority": "Spec-first",
        "Formality": "User stories + EARS, numbered criteria",
        "Pre-code gates": "3 (requirements, design, tasks) + per task",
        "Verification": "Test-driven tasks; PBT (IDE-only)",
        "Traceability": "`_Requirements: X.Y_` per task",
        "Persistent context": "Steering files",
        "Change model": "Edit upstream + Sync Files",
        "Agent roles": "Single agent; task waves",
    },
    "sources": [
        {"label": "Kiro Specs docs", "url": "https://kiro.dev/docs/specs/"},
        {"label": "Requirements-First Feature Specs", "url": "https://kiro.dev/docs/specs/feature-specs/requirements-first/"},
        {"label": "Quick Spec", "url": "https://kiro.dev/docs/specs/quick-spec/"},
        {"label": "Bugfix Specs", "url": "https://kiro.dev/docs/specs/bugfix-specs/"},
        {"label": "Steering", "url": "https://kiro.dev/docs/steering/"},
        {"label": "EARS (Alistair Mavin)", "url": "https://alistairmavin.com/ears/"},
        {"label": "Community-extracted spec prompt (unofficial)", "url": "https://gist.github.com/notdp/19822831b54190bd9c6b34f6b69fadeb"},
        {"label": "cc-sdd (Kiro-style skills for Claude Code)", "url": "https://github.com/gotalab/cc-sdd"},
        {"label": "Böckeler, Understanding SDD tools", "url": "https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html"},
    ],
}
