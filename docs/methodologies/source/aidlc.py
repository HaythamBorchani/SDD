METHOD = {
    "order": 10,
    "id": "aidlc",
    "short": "AI-DLC",
    "name": "AWS AI-DLC (AI-Driven Development Life Cycle)",
    "tagline": "AI drives a staged lifecycle (intent, requirements, units of work, per-unit build) and a person approves every stage.",
    "version": "v2.12.0 (2026-12-09), Classic profile",
    "origin": "AWS (awslabs/aidlc-workflows, MIT-0). Method published by AWS in 2025; since v2 a harness-neutral engine with a native `aidlc` CLI that runs in Claude Code, Kiro, Codex, Cursor, opencode and Copilot.",
    "source_url": "[github.com/awslabs/aidlc-workflows](https://github.com/awslabs/aidlc-workflows/tree/v2.12.0)",
    "cluster": "ceremonial",
    "level": "Spec-first: one record per piece of work (“intent”); team memory and learned rules persist across intents.",
    "status": "Candidate arm 11, added 2026-12-22 after the literature review; runs the upstream engine unchanged. Row 1.6 decides whether it is benchmarked.",
    "summary": (
        "AI-DLC reverses the usual roles: the AI proposes a plan, asks for the decisions it is missing, and does the work, while "
        "a person approves each step. One request (`/aidlc <what to build>`) becomes an **intent** with its own record folder. "
        "A deterministic engine walks the intent through up to 5 phases and 33 stages (Initialization, Ideation, Inception, "
        "Construction, Operation). Each stage writes its questions to a file, collects answers, writes its documents and stops "
        "at an approval gate. Inception ends with **Units of Work** (a dependency graph) and a **Bolt** plan; Construction "
        "builds one Unit at a time, each with an approved code plan and a verified checkpoint, then runs Build and Test once. "
        "Eleven **workflow profiles** (scopes) choose which stages run. The benchmark uses **Classic**, the engine's default: "
        "Inception and Construction only, ending at Build and Test."
    ),
    "philosophy": [
        "**AI drives, humans validate.** The agent plans, asks and builds; a person's reply is required to pass each gate.",
        "**Adaptive ceremony.** The same engine runs 5 stages for a proof of concept or 33 for regulated work; a profile or the adaptive composer picks the route.",
        "**Units of Work and Bolts.** Inception splits the work into Units with a dependency graph; Bolts (short delivery cycles, hours to days) replace sprints.",
        "**Mob Elaboration.** Requirements and stories are meant to be worked out with the whole team in one session; agents play the supporting roles (product, design, developer, quality).",
        "**Everything audited.** A state file, a 145-event audit trail, phase-boundary traceability checks and digest-bound reviews make every decision traceable.",
        "**Learn across intents.** Practices Discovery and the learnings loop write team and project rules into persistent memory.",
    ],
    "quote": {
        "text": "AI-DLC selects a workflow from the request, asks for missing decisions, and stops at approval gates before moving forward.",
        "source": "awslabs/aidlc-workflows README, v2.12.0",
    },
    "when_to_use": [
        "Teams that want an auditable, gated lifecycle with the AI doing most of the writing.",
        "Work big enough to split into several Units with dependencies (services, multi-component features).",
        "Organisations already on AWS tooling (Kiro, Bedrock); the method itself is provider-independent.",
        "Overkill for a one-function change: use the Express or Bugfix profile there (both upstream).",
    ],
    "steps": [
        {"name": "Install and configure", "command": "aidlc config --harness claude", "does": "Writes the `/aidlc` skill, 14 agents, stages, hooks and `.claude/settings.json` into the project, plus `aidlc/` for records and memory.", "outputs": "`.claude/`, `aidlc/`, `aidlc.settings.json`", "gate": ""},
        {"name": "Start an intent", "command": "/aidlc classic <brief>", "does": "Initialization runs inline (record folder, workspace detection, state); the engine shows the plan and its stage and gate counts.", "outputs": "`aidlc-state.md`, `audit/`", "gate": ""},
        {"name": "Practices Discovery", "command": "(stage 2.2)", "does": "Drafts the team's practices from the repo, interviews the person on gaps, and promotes affirmed rules to memory.", "outputs": "`team-practices.md`, `memory/team.md`", "gate": "Interview + stage approval"},
        {"name": "Requirements Analysis", "command": "(stage 2.3)", "does": "Writes a questions file with role-labelled questions, collects answers (guide me, edit file or chat), then writes the requirements.", "outputs": "`requirements.md`", "gate": "Answer questions + approve"},
        {"name": "User Stories", "command": "(stage 2.4, mob)", "does": "Lead drafts stories and personas; design, developer and quality agents contribute when collaborators are on.", "outputs": "`stories.md`, `personas.md`", "gate": "Approve"},
        {"name": "Domain and contract design", "command": "(stages 2.6, 2.8)", "does": "Components and ADRs, then interface contracts between Units.", "outputs": "`components.md`, `decisions.md`, `contract-summary.md`", "gate": "Approve each"},
        {"name": "Units and delivery planning", "command": "(stages 2.7, 2.9)", "does": "Splits the work into Units with a dependency graph, plans Bolts and proposes the verification command every Unit must pass; phase-boundary check runs.", "outputs": "`unit-of-work*.md`, `bolt-plan.md`", "gate": "Approve each + approve the verification command"},
        {"name": "Build each Unit", "command": "(stages 3.1–3.5 per Unit)", "does": "Functional design, NFRs, then a code plan; after Plan Approval the code is generated and the verification command runs at the Unit checkpoint.", "outputs": "Code, tests, per-Unit design files", "gate": "Plan Approval per Unit; checkpoint unless “Continue automatically”"},
        {"name": "Build and Test", "command": "(stage 3.6)", "does": "Runs and reports the tests across all Units; failures always stop and ask.", "outputs": "Test results, quality report", "gate": "Final approval"},
    ],
    "artifacts": [
        {"path": "aidlc/spaces/default/intents/<YYMMDD>-<label>/aidlc-state.md", "what": "Workflow state: scope, stage statuses, settings chosen for this intent."},
        {"path": "…/audit/<host>-<clone>.md", "what": "Append-only audit trail (gate decisions with the person's words, reviews, receipts)."},
        {"path": "…/inception/requirements-analysis/requirements.md", "what": "Requirements, written after the stage's questions file is answered."},
        {"path": "…/inception/user-stories/stories.md · personas.md", "what": "Stories and personas from the mob stage."},
        {"path": "…/inception/units-generation/unit-of-work.md · unit-of-work-dependency.md", "what": "The Units and their dependency graph, which fixes the build order."},
        {"path": "…/inception/delivery-planning/bolt-plan.md", "what": "Bolt grouping, sequencing rationale and the proposed verification command."},
        {"path": "…/construction/<unit>/…", "what": "Per-Unit functional design, NFRs and the code plan."},
        {"path": "aidlc/spaces/default/memory/team.md · project.md", "what": "Persistent rules from Practices Discovery and the learnings loop, read by later intents."},
    ],
    "example": {
        "title": "requirements questions file and a Unit (excerpts)",
        "lang": "markdown",
        "code": """
# inception/requirements-analysis/requirements-analysis-questions.md
## Q1 [Product owner] Is the due date optional when adding a task?
A) Optional  B) Required
[Answer]: A

## Q2 [Product owner] Is a task due today overdue?
A) Yes  B) No, only dates before today
[Answer]: B

## Q3 [Developer] Which date format does `--due` accept?
[Answer]: ISO 8601 (YYYY-MM-DD); anything else is rejected with an error.

# inception/units-generation/unit-of-work.md
## Unit 1: due-date-model
Adds an optional due_date to Task, with validation and storage.
Depends on: none
## Unit 2: overdue-filter
`todo list --overdue` shows tasks whose due date is before today.
Depends on: due-date-model
""",
    },
    "manual": [
        "Install AI-DLC at a pinned release and run `aidlc config --harness claude`, then `aidlc doctor`.",
        "Commit the files it writes, then start with `/aidlc classic <what you want>` (or let it suggest a profile).",
        "Pick an answer mode once (guide me, edit the file, or chat); later stages reuse it.",
        "At each stage, read the documents and reply in your own words: approve, or say what to change.",
        "Check the Units and their dependency graph, and approve a verification command that really runs your tests.",
        "In Construction, approve each Unit's code plan; choose whether checkpoints run automatically.",
        "Review the Build and Test report; failures always stop for you.",
    ],
    "gates": [
        {"gate": "Answer mode (asked once)", "sim": "Always “Guide me”, so every question reaches the stakeholder one by one and is counted."},
        {"gate": "Practices Discovery interview", "sim": "Answer from the shared project facts (stack, test runner, conventions); “not specified” otherwise."},
        {"gate": "Stage questions (each stage)", "sim": "Answer from the hidden brief; “not specified, use your recommendation” when the brief is silent."},
        {"gate": "Stage approval (each stage)", "sim": "Approve unless it contradicts the hidden brief; one change request per contradiction; take “Accept as-is” when it appears after three rounds."},
        {"gate": "Verification command", "sim": "Approve when it runs the project's test suite; otherwise ask for the test runner from the project facts."},
        {"gate": "Construction autonomy offer", "sim": "“Continue automatically” (an upstream option); Plan Approval and failures still come to the stakeholder."},
        {"gate": "Plan Approval (per Unit)", "sim": "Approve unless the plan skips a requirement or contradicts the brief."},
        {"gate": "Failure: retry / skip / abort", "sim": "Retry up to the cap, then abort; the run is recorded as failed."},
    ],
    "headless": {
        "install": [
            "curl -fsSL https://github.com/awslabs/aidlc-workflows/releases/download/v2.12.0/install.sh \\",
            "  | sh -s -- --version 2.12.0 --allow-root --yes --quiet",
            "aidlc config --harness claude --yes",
            "aidlc config --pin 2.12.0 --yes",
        ],
        "template": [
            "Nothing authored here: the arm installs the upstream release unchanged (316 files for Claude Code).",
            "The installer writes `.claude/settings.json` with hooks and 46 pre-approved tool permissions, plus `.mcp.json` and a `.gitignore` block; task repos must not ship their own copies.",
            "`aidlc.settings.json` (model preset) is left unset: the model and effort come from the benchmark, not from AI-DLC's recommendation.",
        ],
        "run": [
            "Build the task image with AI-DLC installed and configured (above); the project is committed before the run.",
            "Start one Claude Agent SDK session with `/aidlc classic <visible brief>`.",
            "Route every `AskUserQuestion` (answer mode, questions, gates, plan approvals) to the simulated stakeholder through the SDK's tool-permission callback; send free-text answers as the next user turn.",
            "Keep the session going turn by turn until Build and Test is approved, a failure is aborted, or a cap is hit; resume with `/aidlc --resume` if a session ends early.",
            "Score with the hidden tests; read the gate and question counts from the audit trail as well as from the driver log.",
        ],
        "caps": [
            "Classic profile, named explicitly (`/aidlc classic`); Express is the gate-free ablation.",
            "Collaborators off, sensors and learnings as Classic ships them; no plugins.",
            "Turn cap per stage and a wall-time and cost budget per run; three change requests per stage at most.",
            "Never set `AIDLC_UNATTENDED` (gates would wait forever) or `AIDLC_SKIP_HUMAN_PRESENCE_GUARD` (the agent could approve its own work).",
        ],
        "deviations": [
            "Mob Elaboration with a team is replaced by one simulated stakeholder answering every role label.",
            "The engine's human-presence guard is satisfied by the stakeholder's turns: it proves a reply was submitted, not that a person wrote it.",
            "Whether picker answers given through the Agent SDK record a human turn is unverified; the harness spike (row 2.2) must check it, with plain user turns as the fallback.",
            "Operation is not run (Classic leaves it as a placeholder), so deployment and observability work is outside the score.",
        ],
    },
    "strengths": [
        "Most complete lifecycle of all arms, with an engine that enforces stage order and gates instead of relying on prompts.",
        "Units of Work with a dependency graph and a verified checkpoint per Unit catch integration problems early.",
        "Audit trail records every gate and question, which makes intervention counts easy to cross-check.",
        "Official lighter profiles (Express, Bugfix, PoC) give clean ablations inside one method.",
        "Runs natively in Claude Code, so no reproduction is needed.",
    ],
    "weaknesses": [
        "Very heavy: a 15-stage Classic plan (after setup) for a small task means many gates, files and tokens.",
        "Fast-moving: a preview release almost daily, stable releases every one to two weeks; pinning is essential.",
        "Installs a large runtime (hooks, 14 agents, MCP config, permissions) that changes the agent's environment more than any other arm.",
        "Designed for a mob of people; a single simulated stakeholder exercises only part of the method.",
        "The human-presence guard and question picker make headless driving the hardest of all arms.",
    ],
    "evidence": [
        "No independent quantitative evaluation found as of 2026-12-22.",
        "Adoption signal only: about 6,700 GitHub stars and an active release train (v2.12.0 stable, daily previews).",
        "AWS's own claims (blog post, method definition paper) could not be checked here: the blog page served no article text to the fetcher.",
    ],
    "hypothesis": "Highest cost, turn count and interventions of all arms; hidden-test pass rate at or above the other ceremonial arms on multi-component tasks, with no gain on small ones.",
    "axes": {
        "Lifetime / authority": "Spec-first, one record per intent",
        "Formality": "Questions files, requirements, stories, ADRs, Unit graph",
        "Pre-code gates": "About 8 stage gates in Classic + Plan Approval per Unit",
        "Verification": "Recorded verification command at each Unit checkpoint; Build and Test",
        "Traceability": "Phase-boundary checks; 145-event audit trail",
        "Persistent context": "`aidlc/…/memory/` team and project rules",
        "Change model": "New intent, or jump back to reopen stages",
        "Agent roles": "14 agents; one lead per stage, collaborators optional",
    },
    "sources": [
        {"label": "awslabs/aidlc-workflows at v2.12.0", "url": "https://github.com/awslabs/aidlc-workflows/tree/v2.12.0"},
        {"label": "Release v2.12.0 notes", "url": "https://github.com/awslabs/aidlc-workflows/releases/tag/v2.12.0"},
        {"label": "Phases and Stages", "url": "https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/04-phases-and-stages.md"},
        {"label": "Workflow Profiles", "url": "https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md"},
        {"label": "Scopes, Depth and Test Strategy (stage-by-scope matrix)", "url": "https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/05-scopes-and-depth.md"},
        {"label": "Interaction Modes (gates, human-presence guard, AIDLC_UNATTENDED)", "url": "https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/07-interaction-modes.md"},
        {"label": "Artifacts Reference", "url": "https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/14-artifacts-reference.md"},
        {"label": "Install and Lifecycle (pinning, automation)", "url": "https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/18-install-and-lifecycle.md"},
        {"label": "AWS DevOps blog: AI-Driven Development Life Cycle (not checked, see Evidence)", "url": "https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/"},
    ],
}
