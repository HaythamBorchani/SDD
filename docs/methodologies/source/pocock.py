METHOD = {
    "order": 5,
    "id": "pocock",
    "short": "Pocock",
    "name": "Matt Pocock's skills",
    "tagline": "Grill until shared understanding, write a disposable spec, slice it into vertical tickets, build each with TDD in a fresh context.",
    "version": "v1.3.2 (2026-10-29), commit `de544d8` (2026-12-10)",
    "origin": "Matt Pocock (AI Hero, Total TypeScript), `mattpocock/skills`. Renamed twice in 2026 (to-prd → to-spec, prd-to-issues → to-tickets).",
    "source_url": "[mattpocock/skills](https://github.com/mattpocock/skills)",
    "cluster": "execution",
    "level": "Spec-first and deliberately disposable; GLOSSARY.md and ADRs are the durable files.",
    "status": "Benchmark arm 5 — multi-session path with a fresh `/implement` per ticket.",
    "summary": (
        "A set of small, composable skills rather than a process that owns the project. The agent **grills** the human in rounds "
        "of numbered questions, each with a recommended answer, until both agree on a shared understanding, updating a glossary and "
        "ADRs along the way. It then writes a PRD-style **spec**, slices it into vertical tracer-bullet **tickets** sized for one "
        "fresh context window, and implements each ticket in a new session with seam-level **TDD**, closing with a two-axis code "
        "review (standards and spec fidelity). The spec is thrown away after shipping."
    ),
    "philosophy": [
        "Small, adaptable, composable skills; process-owning frameworks “take away your control”.",
        "Four failure modes, four fixes: grilling (agent didn't do what I want), shared glossary (too verbose), feedback loops (code doesn't work), design investment (ball of mud).",
        "**Facts are the agent's job, decisions are the human's.**",
        "Context hygiene: grill, spec and tickets in one unbroken window; each implementation starts fresh, inside a ~150k-token “smart zone”.",
        "Vertical slices through every layer, with prefactoring first and explicit blocking edges.",
    ],
    "quote": {"text": "Treat it as disposable after the work ships. Your GLOSSARY.md and ADRs are the files meant to last.", "source": "to-spec docs, mattpocock/skills"},
    "when_to_use": [
        "Developers who want control over each step and a light, editable toolset.",
        "Multi-session features that split cleanly into vertical slices.",
        "For single-session changes the author says to go straight from grilling to `/implement`.",
    ],
    "steps": [
        {"name": "Setup (once)", "command": "/setup-matt-pocock-skills", "does": "Chooses issue tracker (GitHub, GitLab or local `.scratch/` markdown), triage labels, glossary and ADR layout.", "outputs": "`docs/agents/*`, CLAUDE.md block", "gate": "Confirm setup"},
        {"name": "Grill with docs", "command": "/grill-with-docs", "does": "Rounds of numbered questions with recommended answers (“yes” accepts); agent looks up facts; updates GLOSSARY.md and ADRs.", "outputs": "Shared understanding, glossary, ADRs", "gate": "Each round + final confirmation"},
        {"name": "Prototype (optional)", "command": "/prototype", "does": "Throwaway exploration when a question needs code to answer.", "outputs": "Prototype", "gate": ""},
        {"name": "Spec", "command": "/to-spec", "does": "Fixed PRD template; sketches test seams (ideally one) and confirms them first.", "outputs": "Spec (issue or file)", "gate": "Confirm test seams"},
        {"name": "Tickets", "command": "/to-tickets", "does": "Vertical tracer-bullet slices, each fitting one fresh context, with blocking edges.", "outputs": "`.scratch/<feature>/issues/NN-slug.md`", "gate": "Approve the breakdown"},
        {"name": "Implement each ticket", "command": "/implement <ticket>", "does": "Fresh context per ticket; drives `/tdd` one red-green slice at a time at the agreed seams.", "outputs": "Code, tests, commits", "gate": "Confirm TDD seams"},
        {"name": "Code review", "command": "/code-review", "does": "Two parallel fresh subagents: coding standards + smells, and spec fidelity (missing, scope creep, wrong) quoting the spec.", "outputs": "Findings, fixes", "gate": ""},
        {"name": "PR and retro", "command": "/pr · /retro", "does": "Opens the pull request; retrospective on the process.", "outputs": "PR, retro notes", "gate": "PR review and merge"},
    ],
    "artifacts": [
        {"path": "GLOSSARY.md", "what": "Shared domain vocabulary, kept current during grilling (durable)."},
        {"path": "docs/adr/", "what": "Architecture decision records (durable)."},
        {"path": "Spec (issue or file)", "what": "Problem Statement, Solution, long numbered user stories, Implementation Decisions (no file paths or code), Testing Decisions, Out of Scope, Further Notes."},
        {"path": ".scratch/<feature>/issues/NN-slug.md", "what": "One ticket: What to build, Blocked by, `Status: ready-for-agent`, acceptance-criteria checkboxes."},
        {"path": "docs/agents/issue-tracker.md · domain.md", "what": "Output of setup: tracker conventions and domain notes."},
    ],
    "example": {
        "title": "Ticket file (local tracker)",
        "lang": "markdown",
        "code": """
# .scratch/due-dates/issues/02-overdue-list.md
Status: ready-for-agent

## What to build
A narrow but complete path: `todo list --overdue` reads tasks from storage,
filters those due before today, and prints them. Tests at the CLI seam.

## Blocked by
- 01-due-date-field

## Acceptance criteria
- [ ] A task due yesterday is listed
- [ ] A task due tomorrow is not listed
- [ ] A task without a due date is not listed
""",
    },
    "manual": [
        "Install the skills and run setup once; choose a tracker (local markdown is simplest).",
        "Run `/grill-with-docs` on your idea; answer each round (reply “yes” to accept recommendations) until you both confirm shared understanding.",
        "If the work spans sessions, run `/to-spec` and confirm the test seams; otherwise go straight to `/implement`.",
        "Run `/to-tickets` and iterate until you approve the breakdown. Do not clear context before this point.",
        "For each unblocked ticket, start a fresh session and run `/implement <ticket>`; let it drive `/tdd`.",
        "Run `/code-review`, fix findings, open the PR with `/pr`, then `/retro`. Delete the spec once shipped.",
    ],
    "gates": [
        {"gate": "Grilling rounds and shared-understanding confirmation", "sim": "Answer from the hidden brief; where the brief is silent, accept the recommendation (questions are worded so “yes” accepts)."},
        {"gate": "Test-seam confirmation (spec and TDD)", "sim": "Accept the proposed seams unless they contradict the shared test facts."},
        {"gate": "Ticket breakdown approval", "sim": "Approve; one revision round if a ticket is not a vertical slice."},
        {"gate": "PR review and merge", "sim": "Replaced by hidden-test scoring."},
    ],
    "headless": {
        "install": [
            "git clone https://github.com/mattpocock/skills && git -C skills checkout de544d8",
            "# vendor the needed skills into the template's .claude/skills/",
        ],
        "template": [
            "Vendored skills: grilling, domain-modeling, grill-with-docs, to-spec, to-tickets, implement, tdd (with reference files), codebase-design, code-review, pr.",
            "Pre-generated setup output: `docs/agents/issue-tracker.md` (local markdown tracker), `docs/agents/domain.md`, an `## Agent skills` block in CLAUDE.md.",
            "Empty GLOSSARY.md and `docs/adr/`.",
        ],
        "run": [
            "One resumed session for grilling → spec → tickets, answered by the stakeholder turn by turn.",
            "Harness loop: for each ticket whose blockers are resolved, in number order, run a fresh `claude -p \"/implement .scratch/<feature>/issues/NN-slug.md\"`.",
            "Mark the ticket resolved; never feed the parent spec to an implementer.",
            "Score with hidden tests.",
        ],
        "caps": [
            "Always the multi-session path (spec + tickets), even for small tasks, for comparability.",
            "Ticket loop capped at number of tickets + 3.",
            "`/implement-spec` (parallel worktrees) not used.",
        ],
        "deviations": [
            "Departs from his advice to skip the spec for single-session changes.",
            "A fresh process stands in for `/clear` between tickets.",
            "Unattended orchestration is a harness script, which he endorses over agent-driven loops.",
        ],
    },
    "strengths": [
        "Human keeps decisions; agent finds facts.",
        "Vertical slices + fresh context per ticket limit context rot.",
        "Seam-level TDD and two-axis review catch spec drift and scope creep.",
        "Small, readable skills that are easy to audit.",
    ],
    "weaknesses": [
        "Many grilling rounds make it human-intensive.",
        "Weak formal traceability (review quotes the spec).",
        "Fast-changing: renamed twice in 2026; popular accounts describe a retired Ralph-era flow.",
        "No published evaluation.",
    ],
    "evidence": [
        "No quantitative evaluation found.",
        "Adjacent: vertical slicing, fresh contexts and test-first are ingredients with some support (planning and test-in-prompt studies), but nothing isolates this combination.",
    ],
    "hypothesis": "Good hidden-test results from seam TDD; highest intervention count (grilling rounds); lower cost per ticket thanks to small fresh contexts.",
    "axes": {
        "Lifetime / authority": "Spec-first, disposable",
        "Formality": "PRD user stories; agreed seams",
        "Pre-code gates": "3–4 (grill rounds, seams, tickets)",
        "Verification": "Vertical-slice TDD; two-axis review",
        "Traceability": "Weak (review quotes spec)",
        "Persistent context": "GLOSSARY.md, ADRs, docs/agents",
        "Change model": "New spec per feature",
        "Agent roles": "Fact-finding, review and implementer subagents",
    },
    "sources": [
        {"label": "mattpocock/skills README", "url": "https://github.com/mattpocock/skills/blob/main/README.md"},
        {"label": "ask-matt router skill", "url": "https://github.com/mattpocock/skills/blob/main/skills/engineering/ask-matt/SKILL.md"},
        {"label": "to-spec docs", "url": "https://github.com/mattpocock/skills/blob/main/docs/engineering/to-spec.md"},
        {"label": "to-tickets skill", "url": "https://github.com/mattpocock/skills/blob/main/skills/engineering/to-tickets/SKILL.md"},
        {"label": "tdd skill", "url": "https://github.com/mattpocock/skills/blob/main/skills/engineering/tdd/SKILL.md"},
        {"label": "code-review skill", "url": "https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md"},
        {"label": "CHANGELOG", "url": "https://github.com/mattpocock/skills/blob/main/CHANGELOG.md"},
        {"label": "Getting started with Ralph (earlier flow)", "url": "https://www.aihero.dev/getting-started-with-ralph"},
    ],
}
