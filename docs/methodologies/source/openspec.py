METHOD = {
    "order": 4,
    "id": "openspec",
    "short": "OpenSpec",
    "name": "OpenSpec",
    "tagline": "Describe the diff, not the destination: change proposals with delta specs, merged into a living capability spec.",
    "version": "v2.3.0 (2026-12-02)",
    "origin": "Fission AI (`Fission-AI/OpenSpec`, MIT). 1.0 on 2026-01-26, 2.0 (skills only) on 2026-11-11.",
    "source_url": "[Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec) · `@fission-ai/openspec`",
    "cluster": "anchored",
    "level": "Spec-anchored: `openspec/specs/` is a living description of current behaviour.",
    "status": "Benchmark arm 4 — core profile, project scope, CLI archive.",
    "summary": (
        "OpenSpec keeps two folders. `openspec/specs/<capability>/spec.md` describes how the system behaves now; "
        "`openspec/changes/<id>/` holds each proposed change as a proposal, tasks, an optional design, and **delta specs** "
        "(ADDED / MODIFIED / REMOVED / RENAMED requirements with scenarios). After implementation, archiving merges the deltas "
        "into the living spec. It is brownfield-first, starts with nearly empty specs that accumulate, and has a strict validator "
        "that checks the spec format. It is the only method in the set whose spec stays current across changes."
    ),
    "philosophy": [
        "**Brownfield-first**, “fluid not rigid”, “iterative not waterfall”.",
        "“You describe the diff, not the destination”: each change is a delta against the current truth.",
        "Specs start nearly empty and accumulate; “resist the urge to back-fill everything”.",
        "Artifact dependencies are “enablers, not gates”; checkpoints live in the skills' behaviour.",
        "Machine-checkable format (`### Requirement:`, `#### Scenario:`, SHALL/MUST) validated by the CLI.",
    ],
    "quote": {"text": "You describe the diff, not the destination.", "source": "OpenSpec overview docs"},
    "when_to_use": [
        "Existing codebases that receive a stream of changes.",
        "Teams that want a current, readable description of system behaviour, not a pile of per-feature snapshots.",
        "Lighter than Spec Kit or Kiro: no constitution, no test-first step.",
    ],
    "steps": [
        {"name": "Init", "command": "openspec init --scope project --tools claude --profile core", "does": "Writes `openspec/config.yaml`, empty `specs/` and `changes/archive/`, and the skills.", "outputs": "`openspec/`, `.claude/skills/openspec-*`", "gate": ""},
        {"name": "Explore (optional)", "command": "/openspec-explore", "does": "Investigates the codebase and the idea before proposing.", "outputs": "Notes in chat", "gate": ""},
        {"name": "Propose", "command": "/openspec-propose <what>", "does": "Creates the change folder; writes proposal → delta specs → design (if needed) → tasks; asks only about material ambiguity; then stops.", "outputs": "`openspec/changes/<id>/…`", "gate": "Plan review (hard stop after propose)"},
        {"name": "Validate", "command": "openspec validate <id> --strict", "does": "Checks the delta format: SHALL/MUST, ≥1 scenario per requirement, exactly four `#` for scenarios, full MODIFIED blocks.", "outputs": "Validation report", "gate": ""},
        {"name": "Apply", "command": "/openspec-apply-change <id>", "does": "Reads context files from the CLI, works unchecked tasks, runs tests, ticks `[x]`.", "outputs": "Code, ticked tasks", "gate": "Review before archive"},
        {"name": "Verify (optional)", "command": "/openspec-verify-change <id>", "does": "Checks the implementation against the change.", "outputs": "Verification report", "gate": ""},
        {"name": "Archive", "command": "openspec archive <id> --yes", "does": "Merges deltas into `openspec/specs/` deterministically and moves the folder to `changes/archive/YYYY-MM-DD-<id>/`.", "outputs": "Updated living specs", "gate": "Confirm merge"},
    ],
    "artifacts": [
        {"path": "openspec/config.yaml", "what": "Project context and rules (replaced `project.md` in 1.0)."},
        {"path": "openspec/specs/<capability>/spec.md", "what": "Current truth: `## Purpose` and `### Requirement:` blocks with `#### Scenario:` WHEN/THEN."},
        {"path": "openspec/changes/<id>/proposal.md", "what": "Why, What Changes, Capabilities (new/modified), Impact."},
        {"path": "openspec/changes/<id>/specs/<cap>/spec.md", "what": "Delta: `## ADDED|MODIFIED|REMOVED|RENAMED Requirements`; MODIFIED repeats the whole block; REMOVED needs Reason and Migration."},
        {"path": "openspec/changes/<id>/tasks.md", "what": "`- [ ] N.M` tasks, each stating how to verify; each group lands its own tests."},
        {"path": "openspec/changes/<id>/design.md", "what": "Only for cross-cutting, risky or ambiguous changes."},
    ],
    "example": {
        "title": "Delta spec for the change add-due-dates",
        "lang": "markdown",
        "code": """
## ADDED Requirements

### Requirement: Task due dates
The system SHALL let a user attach an optional due date to a task.

#### Scenario: Valid due date
- **WHEN** the user runs `todo add "Pay rent" --due 2026-12-24`
- **THEN** the task is stored with due date 2026-12-24

#### Scenario: Invalid due date
- **WHEN** the user runs `todo add "x" --due 2026-02-30`
- **THEN** the command fails with an error and stores nothing

### Requirement: Overdue listing
The system SHALL list only tasks whose due date is before today when `--overdue` is given.

#### Scenario: Mixed tasks
- **WHEN** tasks are due yesterday, tomorrow and never, and the user runs `todo list --overdue`
- **THEN** only the task due yesterday is shown
""",
    },
    "manual": [
        "Install the CLI and run `openspec init` at project scope; put shared facts in `config.yaml` `context:`.",
        "Leave `openspec/specs/` empty on an existing codebase; let it grow with changes.",
        "For each change, run `/openspec-propose <what you want>`; answer only material questions.",
        "Review the proposal, delta specs and tasks; run `openspec validate <id> --strict`.",
        "Ask it to apply the change; it works through tasks and runs tests.",
        "Review the result, then archive so the deltas merge into the living specs.",
    ],
    "gates": [
        {"gate": "Clarification during propose", "sim": "Answer material questions from the hidden brief; the session is told to record minor assumptions instead of asking."},
        {"gate": "Plan review after propose", "sim": "Approve when validation passes and the proposal matches the brief; on validation failure loop back to propose once."},
        {"gate": "Review before archive", "sim": "Auto-continue to archive after apply."},
        {"gate": "Archive confirmation", "sim": "CLI `--yes` (deterministic merge)."},
    ],
    "headless": {
        "install": [
            "npm install -g @fission-ai/openspec@2.3.0      # Node >= 22.20.0",
            "export OPENSPEC_TELEMETRY=0",
            "openspec init --scope project --tools claude --profile core --no-animation",
        ],
        "template": [
            "`openspec/config.yaml` with the shared project facts in `context:`.",
            "Empty `openspec/specs/` (pre-seeding would be a deviation).",
            "Seven core skills in `.agents/skills/`, copied into `.claude/skills/` (copies on Windows).",
            "Permission `Bash(openspec:*)` allowed.",
        ],
        "run": [
            "Session 1: `claude -p \"/openspec-propose <task brief>\"` with an instruction to record assumptions.",
            "Harness: `openspec validate <id> --strict --json`; loop back on failure.",
            "Gate A: simulated plan approval.",
            "Session 2: `claude -p \"/openspec-apply-change <id>\"` (“The plan is approved. Implement all tasks.”).",
            "`openspec archive <id> --yes`; then score with hidden tests.",
            "On multi-change tasks, the next change starts from the merged living specs.",
        ],
        "caps": [
            "Core profile only; CLI archive chosen over the archive skill and recorded.",
            "Project scope (since 2.1 the default is a global install that would leak state between runs).",
            "No constitution and no test-first step added: the real method has neither.",
        ],
        "deviations": [
            "Human plan review replaced by the simulated stakeholder.",
            "Repo `docs/` still uses 1.x `/opsx:*` names; the template follows 2.x skills and `docs-lab/`.",
        ],
    },
    "strengths": [
        "Only living, merged system spec in the set: built for multi-change work.",
        "Free objective spec-quality signal from `openspec validate --strict`.",
        "Light: fewest spec-phase tokens and least drift in the vendor benchmark.",
        "Strong brownfield story; Thoughtworks Radar moved it to Trial (Nov 2026).",
    ],
    "weaknesses": [
        "No enforced gates; discipline lives in skill behaviour.",
        "No test-first or constitution layer.",
        "Command names changed twice in 2026; docs partly lag.",
        "Keeping specs current demands discipline (Radar caution).",
    ],
    "evidence": [
        "Uvik benchmark (vendor-run): 42/50 merged (84%) vs 72% control, $2.71 per merge, 36 min median, 0.40 defects per merge, 2.4% drift, 105k spec-phase tokens — best of the spec arms but inside the ±10-point noise band.",
        "Panda (preprint): OpenSpec's post-hoc tracing enabled no automated hallucination detection; determinism not significantly different from per-line tracing.",
        "Thoughtworks Radar Vol. 35: Trial; “more predictable agent output with fewer unintended changes” on brownfield code.",
    ],
    "hypothesis": "Small advantage on single changes; its distinctive value should appear only on multi-change chains, which no published study has measured.",
    "axes": {
        "Lifetime / authority": "Spec-anchored (living capability specs)",
        "Formality": "SHALL/MUST + `#### Scenario` WHEN/THEN, validated",
        "Pre-code gates": "1 behavioural (post-propose stop)",
        "Verification": "Per-task verify note; optional verify skill",
        "Traceability": "Requirement names; CLI validation",
        "Persistent context": "`config.yaml` context",
        "Change model": "Deltas merged on archive",
        "Agent roles": "Single agent",
    },
    "sources": [
        {"label": "OpenSpec README", "url": "https://github.com/Fission-AI/OpenSpec/blob/main/README.md"},
        {"label": "Concepts", "url": "https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md"},
        {"label": "Spec schema (schema.yaml)", "url": "https://github.com/Fission-AI/OpenSpec/blob/main/schemas/spec-driven/schema.yaml"},
        {"label": "propose workflow source", "url": "https://github.com/Fission-AI/OpenSpec/blob/main/src/core/templates/workflows/propose.ts"},
        {"label": "CLI reference", "url": "https://github.com/Fission-AI/OpenSpec/blob/main/docs/cli.md"},
        {"label": "Release v2.3.0", "url": "https://github.com/Fission-AI/OpenSpec/releases/tag/v2.3.0"},
        {"label": "Thoughtworks Radar: OpenSpec", "url": "https://www.thoughtworks.com/radar/tools/openspec"},
        {"label": "Uvik SDD Benchmark 2026 (vendor)", "url": "https://uvik.net/spec-driven-development-benchmark/"},
    ],
}
