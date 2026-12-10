METHOD = {
    "order": 7,
    "id": "superpowers",
    "short": "Superpowers",
    "name": "Superpowers",
    "tagline": "Brainstorm a design, plan 2–5-minute TDD tasks, and run each in a fresh subagent with a code review after every task.",
    "version": "v7.0.2 (2026-11-03)",
    "origin": "Jesse Vincent (`obra/superpowers`), created 2025-10-09; supports Claude Code, Codex, Cursor, Gemini CLI, OpenCode and others.",
    "source_url": "[obra/superpowers](https://github.com/obra/superpowers)",
    "cluster": "execution",
    "level": "Spec-first: a design doc and a plan per feature.",
    "status": "Benchmark arm 7 — subagent-driven execution, PR finish.",
    "summary": (
        "Superpowers calls itself “an agentic skills framework & software development methodology”. Its skills trigger "
        "automatically in sequence: **brainstorming** produces a design the human signs off in chunks; **using-git-worktrees** "
        "isolates the work and checks a clean test baseline; **writing-plans** breaks the design into 2–5-minute tasks with exact "
        "file paths, code and verification; **subagent-driven-development** runs each task in a fresh subagent following strict "
        "red-green-refactor, with a code review after each task where critical issues block progress; "
        "**finishing-a-development-branch** offers merge, PR, keep or discard. It has the strongest TDD discipline and the "
        "finest task granularity in the set."
    ),
    "philosophy": [
        "Skills auto-activate: the right discipline applies without the user naming it.",
        "Design before plan, plan before code; the human signs off the design and gives the plan a “go”.",
        "Tiny tasks (about 2–5 minutes) with exact files, code and verification steps.",
        "**Strict test-driven development**: write the failing test, watch it fail, write minimal code, watch it pass, commit.",
        "Fresh subagent per task plus review between tasks; critical review findings block progress.",
    ],
    "quote": {"text": "An agentic skills framework & software development methodology.", "source": "obra/superpowers README"},
    "when_to_use": [
        "Features where TDD discipline and small reviewed steps matter more than formal requirements.",
        "Agents that support subagents and git worktrees.",
        "Less useful when requirements, not execution, are the main risk.",
    ],
    "steps": [
        {"name": "Brainstorm", "command": "brainstorming (auto)", "does": "Asks questions, plays back understanding; small changes agreed in chat, projects get a design doc shown in chunks.", "outputs": "Design document", "gate": "Design sign-off"},
        {"name": "Worktree", "command": "using-git-worktrees (auto)", "does": "Creates a branch and worktree; verifies a clean test baseline.", "outputs": "Isolated worktree", "gate": ""},
        {"name": "Write plan", "command": "writing-plans (auto)", "does": "Tasks of 2–5 minutes, each with files, interfaces and five TDD steps; header with goal, architecture, constraints, review focus.", "outputs": "`docs/superpowers/plans/YYYY-MM-DD-<feature>.md`", "gate": "Plan “go” + choose execution mode"},
        {"name": "Execute tasks", "command": "subagent-driven-development", "does": "Fresh subagent per task; red-green-refactor enforced by test-driven-development.", "outputs": "Code, tests, commits", "gate": ""},
        {"name": "Review between tasks", "command": "requesting-code-review", "does": "Reviews each task; critical issues block progress until fixed.", "outputs": "Review findings", "gate": "Critical issues block"},
        {"name": "Finish", "command": "finishing-a-development-branch", "does": "Offers merge, PR, keep branch or discard.", "outputs": "PR or merged branch", "gate": "Finish choice"},
    ],
    "artifacts": [
        {"path": "Design document", "what": "Agreed design, shown in chunks for sign-off (path unconfirmed; probably `docs/superpowers/specs/`)."},
        {"path": "docs/superpowers/plans/YYYY-MM-DD-<feature>.md", "what": "Header: Goal, Architecture, Tech Stack, Spec link, Global Constraints (verbatim from the spec), Review Focus (likely failure inputs → tests). Tasks: Files (Create/Modify/Test), Interfaces, five TDD steps."},
        {"path": "Git worktree + branch", "what": "Isolated workspace with a verified test baseline."},
    ],
    "example": {
        "title": "One plan task",
        "lang": "markdown",
        "code": """
### Task 3: Overdue filter

**Files:** Modify `src/todo/cli.py` · Test `tests/test_cli_overdue.py`
**Interfaces:** `list_tasks(overdue: bool = False) -> list[Task]`

1. Write the failing test: a task due yesterday is listed, one due tomorrow is not.
2. Run `pytest tests/test_cli_overdue.py` and confirm it fails for the missing flag.
3. Add the `--overdue` option and filter `due_date < date.today()`.
4. Run the test and confirm it passes.
5. Commit: `feat: list overdue tasks`.
""",
    },
    "manual": [
        "Install the plugin/skills for your agent.",
        "Describe the feature; answer the brainstorming questions and sign off the design.",
        "Let it create a worktree and check the test baseline.",
        "Read the plan; say “go” and choose subagent-driven execution.",
        "Watch each task go red → green → commit; fix critical review findings before continuing.",
        "Pick how to finish: merge, PR, keep or discard.",
    ],
    "gates": [
        {"gate": "Design sign-off", "sim": "Answer brainstorming questions from the hidden brief; sign off when the design covers the brief."},
        {"gate": "Plan go + execution mode", "sim": "Approve; execution mode fixed to subagent-driven."},
        {"gate": "Critical review findings", "sim": "No human involvement: the method's own loop fixes them (capped)."},
        {"gate": "Finish choice", "sim": "Fixed to “open PR / keep branch”; scoring by hidden tests."},
    ],
    "headless": {
        "install": [
            "git clone https://github.com/obra/superpowers && git -C superpowers checkout v7.0.2",
            "# vendor skills/ into the template's .claude/skills/",
        ],
        "template": [
            "All Superpowers skills vendored at v7.0.2 (auto-triggering, so the prompt only needs to state the task).",
            "CLAUDE.md with the shared project facts.",
            "Git repository with a passing test baseline.",
        ],
        "run": [
            "Resumed session: task brief → brainstorming questions answered by the stakeholder → design sign-off.",
            "Plan written → simulated “go”, subagent-driven mode.",
            "Execution continues in the same session with subagents per task.",
            "Finish with “keep branch”; score with hidden tests.",
        ],
        "caps": [
            "Subagent-driven execution only.",
            "Review-fix loop and total turns capped.",
            "Worktree created inside the run's container.",
        ],
        "deviations": [
            "Design and plan approvals simulated.",
            "Design-doc path unconfirmed in our research.",
        ],
    },
    "strengths": [
        "Strongest test-first discipline in the set.",
        "Finest task granularity with exact files and code.",
        "Fresh subagent and review per task.",
        "Very widely adopted and actively maintained.",
    ],
    "weaknesses": [
        "Spec is short-lived; no persistent requirements.",
        "Depends on subagents and worktrees.",
        "Many small tasks can raise turn and token counts.",
        "Reported GitHub star count (~336k) looks implausible and is unverified.",
    ],
    "evidence": [
        "No quantitative evaluation found.",
        "Ingredients with support: test-first prompting and independent review; self-judged gates are a known weak point (Abdo & Brom).",
    ],
    "hypothesis": "High hidden-test pass rate and low regression from strict TDD; above-baseline cost and turns.",
    "axes": {
        "Lifetime / authority": "Spec-first",
        "Formality": "Design doc + exact-code tasks",
        "Pre-code gates": "2 (design, plan)",
        "Verification": "Strict red-green-refactor",
        "Traceability": "Review Focus → tests",
        "Persistent context": "None beyond the repo",
        "Change model": "New plan per feature",
        "Agent roles": "Fresh subagent per task + reviewer",
    },
    "sources": [
        {"label": "obra/superpowers README", "url": "https://github.com/obra/superpowers"},
        {"label": "writing-plans skill", "url": "https://raw.githubusercontent.com/obra/superpowers/main/skills/writing-plans/SKILL.md"},
    ],
}
