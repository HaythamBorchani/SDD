METHOD = {
    "order": 3,
    "id": "bmad",
    "short": "BMAD v7",
    "name": "BMAD Method v7",
    "tagline": "“The ticket is the spec”: six personas, a ticket tree and one build skill that sizes itself to the change.",
    "version": "v7.2.1 (2026-12-07; CHANGELOG says 12-06). Legacy line v6.12.x frozen.",
    "origin": "Brian Madison and community (`bmad-code-org/BMAD-METHOD`). v7.0.0 on 2026-11-29 was a ground-up rebuild on the Agent Skills format.",
    "source_url": "[bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD)",
    "cluster": "ceremonial",
    "level": "The ticket is the source of truth at each level (initiative, epic, story).",
    "status": "Benchmark arm 3 — `bmad-build` for single tickets; Sofia epic + `bmad-build-auto` loop for epic-sized tasks.",
    "summary": (
        "Most write-ups describe BMAD v4/v6: Analyst → PM → Architect → Scrum Master → Dev, with PRDs, architecture and sharded "
        "story files. **v7 replaced that pipeline.** It has four activities that are explicitly not a sequence (Clarify, Plan, "
        "Build and verify, Learn and adjust), six personas coordinated by a front-door `bmad` agent, and a ticket tree under "
        "`_bmad-output/` in which every skill reads the ticket first and trusts it. Work is sized by blast radius: small changes go "
        "straight to `bmad-build`, which plans and builds in one shot (≤100 lines) or writes a full plan for approval; connected "
        "work becomes an epic of refined stories written in atomic EARS clauses with a verification table. Only a human marks a story done."
    ),
    "philosophy": [
        "Four activities — Clarify, Plan, Build and verify, Learn and adjust — “are not a sequence”: start where the work is.",
        "**The ticket is the spec**: every skill working on a ticket reads that ticket first and trusts it.",
        "Size by blast radius and stakes, not story counts: no BMAD for an obvious edit, `bmad-build` for one change, epics for connected parts, programs at the top.",
        "Brownfield: do not document code the agent can already read; keep a short verified `AGENTS.md` instead.",
        "Implementation runs in a clean subagent that reads only the plan and its linked files; independent review follows.",
    ],
    "quote": {"text": "The Ticket Is the Spec.", "source": "why-bmad-works-this-way, BMAD-METHOD docs"},
    "when_to_use": [
        "Teams that want one method covering everything from a one-line fix to a multi-epic initiative.",
        "Work where formal requirements (atomic EARS, invariants, verification tables) are worth the effort.",
        "When an unattended loop is needed: v7 documents a machine contract for `bmad-build-auto`.",
    ],
    "steps": [
        {"name": "Setup", "command": "/bmad setup", "does": "Writes layered TOML config `_bmad/`; a short verified `AGENTS.md` via `bmad-project-context` on existing code.", "outputs": "`_bmad/`, `AGENTS.md`", "gate": ""},
        {"name": "Clarify (optional)", "command": "Mary / John", "does": "Brief, PRFAQ or PRD for new products; `[ASSUMPTION]` tags confirmed one by one.", "outputs": "Brief / PRD", "gate": "PRFAQ verdict, PRD validation"},
        {"name": "Plan the tree (epic-sized work)", "command": "/bmad-agent-po (Sofia)", "does": "Initiative → epic → refined stories with atomic EARS clauses, invariants and a verification table; build order in `tickets.toml`.", "outputs": "`_bmad-output/…` ticket files", "gate": "Story-breakdown approval (`refined: true`)"},
        {"name": "Build", "command": "/bmad-build <ticket or task>", "does": "Auto-routes: one-shot for ≤100 lines / ≤5 simple files with no plan gate; full route writes a plan with an immutable intent contract.", "outputs": "Plan file, code", "gate": "Intent-gap questions; plan approval (full route)"},
        {"name": "Implement in clean subagent", "command": "(inside bmad-build)", "does": "Implementer reads only the plan and its linked UX/architecture files.", "outputs": "Code, tests", "gate": ""},
        {"name": "Review", "command": "code review skill", "does": "Independent review; runs non-interactively with `workflow.interactive = false`.", "outputs": "Review findings, repairs", "gate": ""},
        {"name": "Mark done", "command": "(human)", "does": "Build stops at status `built`; only a human marks the story done.", "outputs": "Story status `done`", "gate": "Human marks done"},
        {"name": "Learn and adjust", "command": "retrospective", "does": "Retrospective verdict; Sofia replans the tree when the plan changes mid-flight.", "outputs": "Retro, updated tickets", "gate": "Retrospective verdict"},
    ],
    "artifacts": [
        {"path": "_bmad/ (TOML config)", "what": "Installed configuration; `_bmad/custom/config.toml` fixes route, review and interactivity."},
        {"path": "_bmad-output/initiative-<slug>.md · epic-<slug>.md", "what": "Upper levels of the ticket tree."},
        {"path": "_bmad-output/tickets/story-<slug>.md", "what": "Refined story: flat atomic EARS clauses (one `shall`, ≤25 words, no vague qualifiers), IF…THEN failure paths, invariants, verification table (Case | Input | Expected Observable Output | Check Method), `covers`/`invariants`/`context:` frontmatter."},
        {"path": "_bmad-output/tickets/story-<slug>-plan.md", "what": "Build plan: frontmatter (`status`, `route`, `risk`, `review`, `baseline_revision`) and an immutable `<intent-contract>`; full route adds Always/Never boundaries and an I/O edge-case matrix."},
        {"path": "tickets.toml · tickets.py", "what": "Build order and a script that validates traces (`tickets.py trace`) and gives the next ticket."},
        {"path": "AGENTS.md", "what": "Short, verified project context (brownfield)."},
    ],
    "example": {
        "title": "Refined story excerpt",
        "lang": "markdown",
        "code": """
---
id: story-overdue-list
covers: [EPIC-todo-due-dates]
invariants: [INV-1]
context: [src/todo/model.py, src/todo/cli.py]
refined: true
---
## Requirements
- REQ-1: When a user adds a task with a due date, the system shall store that date.
- REQ-2: When a user runs `todo list --overdue`, the system shall show only tasks due before today.
- REQ-3: If the due date is not a valid calendar date, then the system shall reject the task.
- INV-1: A task without a due date shall never appear in the overdue list.

## Verification
| Case | Input | Expected Observable Output | Check Method |
|---|---|---|---|
| V1 | task due yesterday; `list --overdue` | task listed | e2e test |
| V2 | task without due date; `list --overdue` | task not listed | e2e test |
| V3 | `--due 2026-02-30` | error, non-zero exit | unit test |
""",
    },
    "manual": [
        "Install the v7 skills and run `/bmad setup`; on existing code create a short verified AGENTS.md.",
        "For an obvious one-line edit, skip BMAD.",
        "For one self-contained change, run `/bmad-build <description>`; answer its intent-gap questions and approve the plan on the full route.",
        "For connected work, ask Sofia (`/bmad-agent-po`) for an epic and refined stories; approve the breakdown.",
        "Build stories in `tickets.toml` order with `/bmad-build` (or `/bmad-build-auto` unattended), one fresh chat per skill.",
        "Review each build, then mark the story done yourself.",
        "Run a retrospective; let Sofia adjust the tree when plans change.",
    ],
    "gates": [
        {"gate": "Intent-gap questions (numbered, concrete options)", "sim": "Answer from the hidden brief; with `bmad-build-auto` a halt as `blocked` is scored as its own outcome."},
        {"gate": "Plan approval (full route)", "sim": "Approve when the intent contract matches the brief."},
        {"gate": "Story-breakdown approval", "sim": "Approve the epic's stories; one revision round for missing scope."},
        {"gate": "PRD `[ASSUMPTION]` tags", "sim": "Confirm or correct each tag individually (blanket acceptance leaves tags open)."},
        {"gate": "Mark done", "sim": "Orchestrator marks done after hidden tests run, outside the agent's view."},
    ],
    "headless": {
        "install": [
            "npx skills add bmad-code-org/BMAD-METHOD/skills/core-tools#v7.2.1 --skill '*'",
            "npx skills add bmad-code-org/BMAD-METHOD/skills/method#v7.2.1 --skill '*'",
            "# prerequisites: Node 22+, uv, Git, subagents enabled; run /bmad setup once and commit _bmad/",
        ],
        "template": [
            "Pre-baked `_bmad/` from `/bmad setup`, committed into the template.",
            "`_bmad/custom/config.toml` fixing `workflow.route`, `workflow.review`, `workflow.interactive` (check key names against the skill's `customize.toml`).",
            "Short AGENTS.md with the shared project facts.",
            "Clean git tree on a branch (BMAD makes local commits).",
        ],
        "run": [
            "Single-ticket tasks: `claude -p \"/bmad-build <task> … approve the plan and continue\"` with a written intent-gap policy, or `/bmad-build-auto <intent file>`.",
            "Epic-sized tasks: `/bmad-agent-po` writes epic + stories → simulated breakdown approval.",
            "Loop `/bmad-build-auto` over `tickets.py next`, one fresh session per ticket.",
            "Orchestrator marks stories done after scoring.",
        ],
        "caps": [
            "Pin v7.2.1; v6.12 classic would be a separate arm, never mixed.",
            "Review-repair loop and ticket loop capped.",
            "Do not force PRD + architecture onto small tasks: the faithful route for small work is `bmad-build`.",
        ],
        "deviations": [
            "Human mark-done replaced by the orchestrator after hidden tests.",
            "Organisational sign-offs (PRFAQ, architecture review) are skipped for benchmark-sized tasks, as BMAD's own sizing rules suggest.",
            "Headless operation of setup and planning agents is not documented by a flag; run during template build.",
        ],
    },
    "strengths": [
        "Most formal requirement language in the set, with a machine-checked trace.",
        "Self-sizing: small changes avoid ceremony by design.",
        "Clean-context implementer and independent review.",
        "Documented unattended contract (`bmad-build-auto`).",
    ],
    "weaknesses": [
        "v7 is eleven days old at the pin date; almost all external writing describes v4/v6.",
        "Many concepts and personas to learn.",
        "Token cost was the main critique of earlier versions (anecdotal).",
        "No controlled evidence for any version.",
    ],
    "evidence": [
        "Uvik benchmark reports BMAD at 82% merged (single-sourced in our notes; no cost or defect figures; version unclear).",
        "Critiques are anecdotal and target v4/v6: a second-hand report of ~230M tokens in a week; INNOQ on stories ballooning into 1,000-line specs.",
        "No controlled study of BMAD found.",
    ],
    "hypothesis": "Strong on hidden tests where the verification table maps to them; `blocked` outcomes on underspecified tasks instead of wrong guesses.",
    "axes": {
        "Lifetime / authority": "Ticket is source of truth per level",
        "Formality": "Atomic EARS ≤25 words, INV-N, verification table",
        "Pre-code gates": "0 (one-shot) to plan approval + org sign-offs",
        "Verification": "Verification matrix, independent review; human done",
        "Traceability": "IDs + `tickets.py trace`",
        "Persistent context": "Short verified AGENTS.md",
        "Change model": "Learn-and-adjust; Sofia replans",
        "Agent roles": "Six personas; clean implementer and review subagents",
    },
    "sources": [
        {"label": "BMAD CHANGELOG", "url": "https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md"},
        {"label": "How BMAD works", "url": "https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/how-bmad-works.md"},
        {"label": "Why BMAD works this way", "url": "https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/why-bmad-works-this-way.md"},
        {"label": "Build a change", "url": "https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/build/build-a-change.md"},
        {"label": "Autonomous-loop contract", "url": "https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/autonomous-loop-contract.md"},
        {"label": "Ticket tree", "url": "https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/ticket-tree.md"},
        {"label": "Story template", "url": "https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/method/bmad-agent-po/assets/story-template.md"},
        {"label": "Install BMAD", "url": "https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/install-bmad.md"},
    ],
}
