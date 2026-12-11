METHOD = {
    "order": 6,
    "id": "dlai-template",
    "short": "DLAI template",
    "name": "DeepLearning.AI course template",
    "tagline": "The DeepLearning.AI course method — a three-file constitution, small roadmap phases, per-feature requirements, plan and validation — extended with IDs, approvals and test-first.",
    "version": "Git tag `dlai-template-v1` of this repo (course repo, April 2026)",
    "origin": "Course “Spec-Driven Development with Coding Agents” (DeepLearning.AI × JetBrains, Paul Everitt, ~April 2026). The template extends it.",
    "source_url": "[course repo](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files) · this repository",
    "cluster": "ceremonial",
    "level": "Weakly spec-anchored: dated feature specs persist; constitution, roadmap and changelog stay current.",
    "status": "Benchmark arm 6 (DLAI template). The course-faithful variant is an optional ablation.",
    "summary": (
        "The course teaches a project **constitution** (`mission.md`, `tech-stack.md`, `roadmap.md`) and a loop per roadmap phase: "
        "branch, a dated folder with `requirements.md`, `plan.md` (numbered task groups) and `validation.md` (definition of done), "
        "an interview before writing, “Implement the remaining task groups”, verify, changelog, merge, replan. The DeepLearning.AI course template "
        "keeps that skeleton and adds a requirements-engineering layer: requirement IDs (US, R, NF, C) mapped to checks (V, M, A) in a "
        "coverage table, a `clarify-spec` gate with a draft → clarified → approved status, two explicit approvals before code, "
        "test-first, a do-not boundaries list, and an agent-written changelog with deviations and lessons. The human merges."
    ),
    "philosophy": [
        "**Intent fidelity** instead of vibe coding: write down what you want before the agent builds.",
        "Agents are stateless, so context lives in files that survive sessions (constitution, specs, changelog).",
        "Very small roadmap phases, each shippable and fully tested on its own.",
        "Spec and code change together; the plan is updated when the code has to differ.",
        "Agent replaceability: the method does not depend on one agent (template targets OpenCode, works with others).",
    ],
    "quote": {"text": "You must use your AskUserQuestion tool … before writing to disk.", "source": "Course feature-spec prompt (Lesson 05)"},
    "when_to_use": [
        "Projects built feature by feature over time, where the roadmap and changelog are worth keeping.",
        "Teams that want explicit approvals and test-first without installing a tool.",
        "Learning SDD: the course is beginner-level; the template adds rigour on top.",
    ],
    "steps": [
        {"name": "Constitution", "command": "constitution skill", "does": "Interview (new project) or document existing code; writes mission, tech-stack, roadmap with assumptions to confirm.", "outputs": "`specs/mission.md`, `tech-stack.md`, `roadmap.md`", "gate": "Confirm assumptions"},
        {"name": "Feature spec", "command": "feature-spec skill", "does": "Finds the current roadmap phase, interviews, scaffolds the dated folder with IDs and coverage table.", "outputs": "`specs/YYYY-MM-DD-name/requirements.md`, `plan.md`, `validation.md`", "gate": "Interview answers"},
        {"name": "Clarify", "command": "clarify-spec skill", "does": "Up to 7 questions with suggested defaults; the agent never answers its own questions; status draft → clarified → approved.", "outputs": "Clarifications in requirements.md", "gate": "Answer + approve requirements"},
        {"name": "Plan review", "command": "(AGENTS.md step 4–5)", "does": "Agent reads requirements, plan, validation; anything unclear goes under “Open questions”, then stops.", "outputs": "Approved plan.md", "gate": "Approve plan"},
        {"name": "Tests first", "command": "(AGENTS.md step 6)", "does": "Feature branch; tests from validation.md named after behaviour; confirmed failing; test names written next to checks.", "outputs": "Failing tests", "gate": ""},
        {"name": "Implement", "command": "“Implement the remaining task groups”", "does": "Task group by task group, ticking plan.md, committing per group; plan.md updated if code must differ.", "outputs": "Code, commits", "gate": "Ask before deviating from requirements"},
        {"name": "Validate", "command": "(AGENTS.md step 8)", "does": "Runs every check in validation.md and reports in its format.", "outputs": "Validation report", "gate": "Confirm report"},
        {"name": "Changelog and PR", "command": "changelog skill", "does": "Dated entry with deviations from spec and lessons for the constitution; opens the PR.", "outputs": "CHANGELOG.md entry, PR", "gate": "Human merges + replans"},
    ],
    "artifacts": [
        {"path": "specs/mission.md · tech-stack.md · roadmap.md", "what": "Constitution: why, how, when; roadmap as a status table with a replanning checklist."},
        {"path": "specs/YYYY-MM-DD-name/requirements.md", "what": "User stories (US), requirements (R), non-functional (NF), constraints (C); status and clarifications."},
        {"path": "specs/YYYY-MM-DD-name/plan.md", "what": "Numbered task groups with checkboxes and Open questions."},
        {"path": "specs/YYYY-MM-DD-name/validation.md", "what": "Checks V (automated), M (manual), A (acceptance), a coverage table where every R and NF appears, test names next to checks, report format."},
        {"path": "AGENTS.md", "what": "Entry point: file map, skills, 10-step workflow, do-not boundaries."},
        {"path": "CHANGELOG.md · backlog/", "what": "What shipped (with deviations and lessons) and dated research notes."},
    ],
    "example": {
        "title": "requirements.md and validation.md excerpts",
        "lang": "markdown",
        "code": """
## Requirements            (status: approved)
- R1: A user can add a task with an optional due date (YYYY-MM-DD).
- R2: `todo list --overdue` shows only tasks whose due date is before today.
- R3: An invalid date is rejected with a clear error and exit code 1.
- NF1: Listing 10,000 tasks with --overdue takes under 200 ms.

## validation.md
| Check | Type | Verifies | Test |
|---|---|---|---|
| V01 | auto | R1 | test_add_stores_due_date |
| V02 | auto | R2 | test_overdue_lists_only_past_due_tasks |
| V03 | auto | R3 | test_invalid_due_date_is_rejected |
| V04 | auto | NF1 | test_overdue_listing_is_fast_for_10k_tasks |

Coverage: R1 V01 · R2 V02 · R3 V03 · NF1 V04
""",
    },
    "manual": [
        "Run the constitution skill; confirm its assumptions; keep each file to about two screens.",
        "Put very small features on the roadmap; mark one `current`.",
        "Run feature-spec for the current phase and answer the interview.",
        "Run clarify-spec; answer its questions and set requirements to approved.",
        "Review plan.md; resolve Open questions; approve it.",
        "Let the agent write failing tests first, then implement task group by task group.",
        "Read the validation report, approve the changelog entry, merge yourself, and run the replanning checklist.",
    ],
    "gates": [
        {"gate": "Constitution assumptions", "sim": "Pre-filled once per task from the shared brief (not part of the per-feature run)."},
        {"gate": "Feature interview", "sim": "Answer from the hidden brief; accept suggested defaults when silent."},
        {"gate": "Clarify answers + requirements approval", "sim": "Answer from the brief; approve when no question is open."},
        {"gate": "Plan approval", "sim": "Approve when Open questions is empty."},
        {"gate": "Mid-build deviation questions", "sim": "Answer from the brief; log each as an intervention."},
        {"gate": "Validation report, changelog, merge, replan", "sim": "Merge-on-green after hidden tests; changelog approved as written; replanning replaced by scripted change requests."},
    ],
    "headless": {
        "install": [
            "git archive dlai-template-v1 | tar -x -C template/     # the pinned template",
        ],
        "template": [
            "`CLAUDE.md` importing `@AGENTS.md`, `@specs/mission.md`, `@specs/tech-stack.md`, `@specs/roadmap.md`.",
            "The four skills copied into `.claude/skills/` (constitution, feature-spec, clarify-spec, changelog).",
            "Constitution files filled from the shared brief once per task.",
            "`examples/recipe-box/` kept or dropped consistently (a worked example shapes output).",
        ],
        "run": [
            "Session: feature-spec skill on the current phase; “ask me … and wait” becomes “write your questions and stop”; answered on the resumed turn.",
            "clarify-spec → simulated answers → approval.",
            "Plan review → simulated approval.",
            "`claude -p` implementation session: tests first, then task groups.",
            "Validation report; merge-on-green after hidden tests.",
        ],
        "caps": [
            "Full 10-step workflow; the course-faithful variant (no IDs, no clarify, no boundaries, agent merges) is a separate ablation.",
            "Implementation retries capped.",
        ],
        "deviations": [
            "Template targets OpenCode; the arm adapts it to Claude Code with a CLAUDE.md and copied skills.",
            "Human merge and replanning replaced by merge-on-green and scripted change requests.",
            "The template's author also designs the benchmark: flag as a threat to validity.",
        ],
    },
    "strengths": [
        "Mandatory test-first and an ID coverage table: obligations are explicit and executable.",
        "Two explicit approvals before code; boundaries list prevents common agent failures.",
        "Tool-free: plain Markdown and skills, portable across agents.",
        "Changelog records deviations and lessons, feeding the constitution.",
    ],
    "weaknesses": [
        "Many gates: human-intensive.",
        "Feature specs are dated snapshots; no consolidated living system spec.",
        "Course itself adds tests only after the first feature and lets the agent merge.",
        "Two repo claims don't hold: branch names differ from the course; the `ed-an/agents` prompts link is unverified.",
    ],
    "evidence": [
        "No quantitative evaluation of the course method or the template exists.",
        "Its ingredients have support: explicit behavioural obligations (−47.2% failures in one experiment) and executable acceptance checks.",
    ],
    "hypothesis": "Fewer hidden-test failures than the baselines thanks to test-first and coverage; more interventions and turns; the course-faithful ablation isolates what the additions buy.",
    "axes": {
        "Lifetime / authority": "Spec-anchored (weak); deviations recorded",
        "Formality": "IDs US/R/NF/C; measurable NFRs",
        "Pre-code gates": "4 + 4 later",
        "Verification": "Test-first; coverage table; report format",
        "Traceability": "R/NF → V checks → test names",
        "Persistent context": "Constitution + CHANGELOG + backlog",
        "Change model": "Plan updated with code; replan checklist",
        "Agent roles": "Single agent; review subagents",
    },
    "sources": [
        {"label": "Course page", "url": "https://www.deeplearning.ai/short-courses/spec-driven-development-with-coding-agents/"},
        {"label": "Course companion repo", "url": "https://github.com/https-deeplearning-ai/sc-spec-driven-development-files"},
        {"label": "Lesson 05 prompts (feature spec)", "url": "https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/prompts/Lesson_05_prompts.md"},
        {"label": "DLAI template: AGENTS.md (tag dlai-template-v1)", "url": "https://github.com/HaythamBorchani/SDD/blob/dlai-template-v1/AGENTS.md"},
        {"label": "DLAI template: feature-spec skill", "url": "https://github.com/HaythamBorchani/SDD/blob/dlai-template-v1/.agents/skills/feature-spec/SKILL.md"},
        {"label": "DLAI template: clarify-spec skill", "url": "https://github.com/HaythamBorchani/SDD/blob/dlai-template-v1/.agents/skills/clarify-spec/SKILL.md"},
    ],
}
