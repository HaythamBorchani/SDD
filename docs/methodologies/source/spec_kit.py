METHOD = {
    "order": 1,
    "id": "spec-kit",
    "short": "Spec Kit",
    "name": "GitHub Spec Kit",
    "tagline": "A project constitution, nine template-driven skills and a convergence loop that turns specs into code.",
    "version": "v1.5.0 (2026-12-09)",
    "origin": "GitHub (open source, `github/spec-kit`); announced 2025, 1.0 on 2026-08-21, releases every few days.",
    "source_url": "[github/spec-kit](https://github.com/github/spec-kit) · `specify-cli`",
    "cluster": "ceremonial",
    "level": "Spec-first in practice; aspires to spec-anchored.",
    "status": "Benchmark arm 1 — full path, converge capped at 3 iterations.",
    "summary": (
        "Spec Kit inverts the usual relation between code and documents: the specification is the primary artifact and code "
        "is generated from it. A project **constitution** holds non-negotiable principles. Each feature then goes through a chain "
        "of skills (specify, clarify, plan, checklist, tasks, analyze, implement, converge), each a Markdown prompt that fills a "
        "strict template and re-reads files instead of chat history. The templates are the main lever: they cap uncertainty "
        "markers, force testable user stories and numbered requirements, and gate the plan against the constitution. It is the "
        "heaviest method in the set and the one with the most artifacts."
    ),
    "philosophy": [
        "“Specifications don't serve code — code serves specifications”; maintaining software means evolving specifications.",
        "Templates exist to **constrain the LLM**: no implementation detail in the spec, explicit `[NEEDS CLARIFICATION]` markers, checklists and constitutional gates.",
        "A **constitution** (`.specify/memory/constitution.md`) holds principles every later phase is checked against.",
        "Every step reads files, not chat history, so each phase can run in a fresh session.",
        "IDs (FR, SC, US, T, CHK) run through every artifact so analyze and converge can check coverage.",
    ],
    "quote": {"text": "Specifications don't serve code — code serves specifications.", "source": "spec-driven.md, github/spec-kit"},
    "when_to_use": [
        "Multi-file features where a written spec, plan and contracts will be reviewed by several people.",
        "Teams that want explicit, versioned project principles checked at plan time.",
        "Less suited to small changes and bug fixes: reviewers report heavy Markdown volume and review time.",
    ],
    "steps": [
        {"name": "Constitution", "command": "/speckit-constitution <principles>", "does": "Fills the constitution template once per project: declarative, testable principles with a semantic version.", "outputs": "`.specify/memory/constitution.md`", "gate": ""},
        {"name": "Specify", "command": "/speckit-specify <what and why>", "does": "Writes the feature spec; at most 3 `[NEEDS CLARIFICATION]` markers, asked as Q1–Q3 A/B/C tables; self-validates against a 16-item checklist.", "outputs": "`specs/NNN-name/spec.md`, `checklists/requirements.md`", "gate": "Answer Q1–Q3; review spec"},
        {"name": "Clarify", "command": "/speckit-clarify [focus]", "does": "Scans a 10-category taxonomy; asks at most 5 questions, exactly one at a time, each with a recommended answer.", "outputs": "`## Clarifications` session in spec.md", "gate": "Answer each question"},
        {"name": "Plan", "command": "/speckit-plan <stack, architecture>", "does": "Technical plan with a Constitution Check before and after design; errors on gate failures or open clarifications.", "outputs": "plan.md, research.md, data-model.md, contracts/, quickstart.md", "gate": "Review plan"},
        {"name": "Checklist", "command": "/speckit-checklist [domain]", "does": "“Unit tests for English”: CHK items that test the requirements' quality; must not tick its own items.", "outputs": "`checklists/<domain>.md`", "gate": "Reviewer ticks items"},
        {"name": "Tasks", "command": "/speckit-tasks", "does": "Dependency-ordered tasks: Setup → Foundational → one phase per user story (P1 first) → Polish; tests only if requested.", "outputs": "tasks.md", "gate": ""},
        {"name": "Analyze", "command": "/speckit-analyze", "does": "Read-only consistency report across spec, plan, tasks and constitution; at most 50 findings, constitution conflicts are CRITICAL.", "outputs": "Report only", "gate": "Approve remediation"},
        {"name": "Implement", "command": "/speckit-implement", "does": "Executes tasks, ticks `[X]`; stops with “proceed? (yes/no)” if any checklist item is unchecked.", "outputs": "Code, ticked tasks", "gate": "Proceed if checklist open"},
        {"name": "Converge", "command": "/speckit-converge", "does": "Compares code to spec/plan/tasks and appends convergence tasks (missing, partial, contradicts, unrequested); loop with implement until “Converged”.", "outputs": "Appended `## Phase N: Convergence` tasks", "gate": ""},
    ],
    "artifacts": [
        {"path": ".specify/memory/constitution.md", "what": "Project principles with a Sync Impact Report and semantic version."},
        {"path": "specs/NNN-name/spec.md", "what": "Prioritised, independently testable user stories with Given/When/Then scenarios, edge cases, `FR-###` requirements, key entities, technology-agnostic `SC-###` success criteria, assumptions."},
        {"path": "specs/NNN-name/plan.md", "what": "Technical context, Constitution Check, project structure, complexity tracking."},
        {"path": "research.md · data-model.md · contracts/ · quickstart.md", "what": "Design outputs of the plan phase."},
        {"path": "specs/NNN-name/tasks.md", "what": "`- [ ] T012 [P] [US1] Description with file path` lines grouped by phase."},
        {"path": "checklists/*.md", "what": "Requirement-quality checklists with CHK IDs and traceability references."},
        {"path": ".specify/feature.json", "what": "Active feature pointer (branching is opt-in since v0.10.0)."},
    ],
    "example": {
        "title": "spec.md and tasks.md excerpts",
        "lang": "markdown",
        "code": """
### User Story 1 - See overdue tasks (Priority: P1)
A user lists only the tasks whose due date has passed.
**Why this priority**: core value of due dates.
**Independent Test**: create tasks with past and future due dates, run the list.
**Acceptance Scenarios**:
1. **Given** a task due yesterday, **When** the user runs `todo list --overdue`, **Then** it is shown.
2. **Given** a task due tomorrow, **When** the user runs `todo list --overdue`, **Then** it is not shown.

- **FR-001**: System MUST let a user set a due date on a task.
- **FR-002**: System MUST list only tasks whose due date is before today with `--overdue`.
- **FR-003**: System MUST reject due dates that are not valid calendar dates [NEEDS CLARIFICATION: accepted formats?]
- **SC-001**: Users can find all overdue tasks with one command.

## Phase 3: User Story 1 (P1)
- [ ] T010 [P] [US1] Add due_date field to Task model in src/todo/model.py
- [ ] T011 [US1] Implement --overdue filter in src/todo/cli.py
""",
    },
    "manual": [
        "Install the CLI and run `specify init` in the repo with your agent's integration.",
        "Write the constitution once: 5–9 declarative, testable principles (testing, simplicity, interfaces).",
        "For each feature, describe **what and why** only to `/speckit-specify`; answer its Q1–Q3 tables.",
        "Run `/speckit-clarify` when anything is ambiguous; answer one question at a time.",
        "Give stack and architecture to `/speckit-plan`; fix any Constitution Check failure before moving on.",
        "Optionally run `/speckit-checklist` and tick the items yourself; then `/speckit-tasks` and `/speckit-analyze`.",
        "Run `/speckit-implement`, then `/speckit-converge`; repeat the pair until it reports Converged. Review the diff.",
    ],
    "gates": [
        {"gate": "Specify Q1–Q3 tables", "sim": "Answer from the hidden brief; pick the recommended option when the brief is silent."},
        {"gate": "Clarify (≤5 sequential questions)", "sim": "Multi-turn driver (`--resume`); one answer per turn from the brief."},
        {"gate": "Spec and plan review (official workflow gates)", "sim": "Approve when no `[NEEDS CLARIFICATION]` remains; count revision rounds."},
        {"gate": "Checklist ticking", "sim": "Simulated reviewer ticks items the spec satisfies; unticked items go back once."},
        {"gate": "Analyze remediation approval", "sim": "Approve remediation of CRITICAL and HIGH findings only."},
        {"gate": "Implement “proceed?” prompt", "sim": "Never reached if the checklist is complete; otherwise answer yes and log it."},
    ],
    "headless": {
        "install": [
            "uvx --from git+https://github.com/github/spec-kit.git@v1.5.0 specify init --here --force \\",
            "    --non-interactive --integration claude --script sh   # or --script py without PowerShell 7",
        ],
        "template": [
            "`.specify/` and `.claude/skills/speckit-*/SKILL.md` snapshotted once from `specify init`, not re-initialised per run.",
            "Git, agent-context and github extensions left off (the default).",
            "A pre-filled constitution generated from the shared project facts, identical for every task.",
            "Optionally `--integration-options=\"--no-model-invocation\"` so only the harness invokes phases.",
        ],
        "run": [
            "`claude -p \"/speckit-specify <task brief>\"`; stakeholder answers Q1–Q3 on a resumed turn.",
            "`/speckit-clarify` as a multi-turn session, one answer per turn.",
            "`/speckit-plan <shared stack facts>`; simulated spec/plan approval.",
            "`/speckit-checklist`, simulated ticking; `/speckit-tasks`; `/speckit-analyze` with remediation policy.",
            "Loop `/speckit-implement` → `/speckit-converge` until “Converged” or the cap.",
            "Score with hidden tests outside the workspace.",
        ],
        "caps": [
            "Full path, fixed for every task (the shorter path is an optional ablation).",
            "Converge loop capped at 3 iterations.",
            "Skill prompts used verbatim: they encode the limits (3 markers, 5 questions, 50 findings, append-only converge).",
            "Tests are generated only if the shared project facts ask for them, as in the real method.",
        ],
        "deviations": [
            "Human review is replaced by the simulated stakeholder and reviewer.",
            "Windows PowerShell 5.1 is deprecated in v1.5.0; run the `sh` or `py` scripts.",
        ],
    },
    "strengths": [
        "Most complete artifact set: spec, plan, data model, contracts, quickstart, tasks.",
        "Hard limits written into prompts make runs comparable and reproducible.",
        "IDs across artifacts enable automated consistency checks (analyze, converge).",
        "Every step reads files, so phases restart cleanly in fresh sessions.",
        "Large, active project with about 45 agent integrations.",
    ],
    "weaknesses": [
        "Heaviest Markdown volume and review load in the set.",
        "Overkill for small features and bug fixes (Böckeler, Eberhardt).",
        "Philosophy document (nine articles, Phase −1 gates) is not what the shipped templates contain.",
        "Tests are optional unless requested; converge loop has no built-in limit.",
        "Fast release cadence: results are only valid for the pinned version.",
    ],
    "evidence": [
        "Uvik benchmark (vendor-run, Spec Kit v1.0): 40/50 merged (80%) vs 72% control, $3.33 per merge, median 44 min, 0.57 defects per merge, 12.5% spec drift — the heaviest of the spec arms.",
        "Scott Logic (Eberhardt, 2025): 33.5 + 23.5 min agent time vs 8 min iterative; 2,577 + 2,262 lines of Markdown for ~1,000 lines of code; ~5.5 h review; still one bug.",
        "Panda (preprint): Spec Kit's artifact-level traceability enabled no automated hallucination detection, unlike per-line citations.",
        "Thoughtworks Radar flagged “instruction bloat” (April 2026); its ring is unconfirmed in our notes.",
    ],
    "hypothesis": "Highest spec-phase token cost and Markdown volume; benefit, if any, concentrated on multi-file features with planted ambiguity.",
    "axes": {
        "Lifetime / authority": "Spec-first in practice",
        "Formality": "User stories + Given/When/Then; FR/SC MUST",
        "Pre-code gates": "2 formal + structured Q&A",
        "Verification": "Tests if requested; analyze + converge self-checks",
        "Traceability": "FR/SC/US/T/CHK IDs",
        "Persistent context": "Constitution",
        "Change model": "New numbered folder per feature",
        "Agent roles": "Single agent; optional research agents",
    },
    "sources": [
        {"label": "spec-driven.md", "url": "https://github.com/github/spec-kit/blob/main/spec-driven.md"},
        {"label": "Command templates (templates/commands/)", "url": "https://github.com/github/spec-kit/tree/main/templates/commands"},
        {"label": "Quickstart", "url": "https://github.github.io/spec-kit/quickstart.html"},
        {"label": "Official workflow.yml", "url": "https://github.com/github/spec-kit/blob/main/workflows/speckit/workflow.yml"},
        {"label": "Release v1.5.0", "url": "https://github.com/github/spec-kit/releases/tag/v1.5.0"},
        {"label": "Böckeler, Understanding SDD tools (martinfowler.com)", "url": "https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html"},
        {"label": "Eberhardt, Putting Spec Kit through its paces (Scott Logic)", "url": "https://blog.scottlogic.com/2025/11/26/putting-spec-kit-through-its-paces-radical-idea-or-reinvented-waterfall.html"},
        {"label": "Uvik SDD Benchmark 2026 (vendor)", "url": "https://uvik.net/spec-driven-development-benchmark/"},
    ],
}
