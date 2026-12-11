METHOD = {
    "order": 9,
    "id": "anthropic",
    "short": "Anthropic",
    "name": "Anthropic's Claude Code workflow",
    "tagline": "Interview me until you could write the spec, write SPEC.md, build in a fresh session, review the diff with a subagent.",
    "version": "Claude Code best-practices page as of 2026-12-10 (archive a copy)",
    "origin": "Anthropic, official Claude Code documentation (living page).",
    "source_url": "[code.claude.com/docs/en/best-practices](https://code.claude.com/docs/en/best-practices)",
    "cluster": "baseline",
    "level": "Spec-first: one SPEC.md per task.",
    "status": "Benchmark arm 9 — the low-ceremony SDD floor.",
    "summary": (
        "The official low-ceremony SDD for the fixed agent. When requirements are unclear, the agent interviews the human with "
        "multiple-choice questions until it could write the spec, then writes `SPEC.md`. A **fresh session** builds from that "
        "spec with clean context and a written definition of done. A **subagent** then reviews the diff against `SPEC.md`, "
        "checking every requirement is implemented and the listed edge cases have tests. Three steps, no tool to install. It "
        "tests the critics' central question: does heavier SDD beat a written spec plus fresh context plus independent review?"
    ),
    "philosophy": [
        "Write down what done looks like before running a task unattended: “a goal condition, a spec file, or a failing test.”",
        "Interview first when requirements are unclear; vague prompts are fine while exploring.",
        "Fresh context for the build, so it starts from the spec rather than a long conversation.",
        "Independent review by a subagent against the spec.",
        "Deterministic rules belong in hooks; path-scoped rules in `.claude/rules/`.",
    ],
    "quote": {"text": "Interview me until you could write the spec, then write it to SPEC.md.", "source": "Claude Code best practices"},
    "when_to_use": [
        "Any task where requirements are not fully clear but a full SDD process is too heavy.",
        "As the default floor before adopting a heavier method.",
    ],
    "steps": [
        {"name": "Interview", "command": "“Interview me until you could write the spec, then write it to SPEC.md.”", "does": "Multiple-choice questions until the answers add up to a spec.", "outputs": "Answers", "gate": "Answer the interview"},
        {"name": "Write SPEC.md", "command": "(same session)", "does": "Requirements, edge cases and definition of done in one file.", "outputs": "`SPEC.md`", "gate": ""},
        {"name": "Build in a fresh session", "command": "“Implement SPEC.md.”", "does": "Clean context; builds against the written definition of done.", "outputs": "Code, tests", "gate": ""},
        {"name": "Subagent review", "command": "“Use a subagent to review the diff against SPEC.md …”", "does": "Checks every requirement is implemented and listed edge cases have tests; fixes follow.", "outputs": "Review findings, fixes", "gate": ""},
    ],
    "artifacts": [
        {"path": "SPEC.md", "what": "The spec written from the interview: requirements, edge cases, definition of done."},
        {"path": "CLAUDE.md", "what": "Project facts and conventions."},
    ],
    "example": {
        "title": "SPEC.md",
        "lang": "markdown",
        "code": """
# Due dates for tasks

## Requirements
- `todo add <title> --due YYYY-MM-DD` stores an optional due date.
- `todo list --overdue` prints only tasks whose due date is before today.
- Invalid dates are rejected with an error and exit code 1.

## Edge cases
- Task without a due date: never overdue.
- Task due today: not overdue.

## Done when
- All requirements implemented, each edge case covered by a test, `pytest` passes.
""",
    },
    "manual": [
        "Start a session and ask the agent to interview you until it could write the spec, then write SPEC.md.",
        "Read SPEC.md and correct it.",
        "Start a fresh session: “Implement SPEC.md.”",
        "Ask for a subagent review of the diff against SPEC.md; fix what it finds.",
    ],
    "gates": [
        {"gate": "Interview", "sim": "Answer each multiple-choice question from the hidden brief."},
    ],
    "headless": {
        "install": [
            "# nothing to install; archive a copy of the best-practices page with the run",
        ],
        "template": [
            "CLAUDE.md with the shared project facts.",
            "Three fixed prompts (interview, build, review) stored with the arm.",
        ],
        "run": [
            "Resumed session: interview prompt + task brief; stakeholder answers until SPEC.md is written.",
            "Fresh `claude -p \"Implement SPEC.md\"`.",
            "Fresh `claude -p` with the review prompt (subagent review against SPEC.md, then fix).",
            "Score with hidden tests.",
        ],
        "caps": [
            "Interview capped at a fixed number of turns.",
            "One review-and-fix round.",
        ],
        "deviations": [
            "The page is a living document; the archived copy defines the arm.",
        ],
    },
    "strengths": [
        "Native to the fixed agent; nothing to install.",
        "Minimal ceremony and cost.",
        "Contains the ingredients critics consider essential: written spec, fresh context, independent review.",
    ],
    "weaknesses": [
        "No persistent context beyond CLAUDE.md.",
        "No traceability, no enforced test-first.",
        "Quality depends on interview depth.",
    ],
    "evidence": [
        "No evaluation of this exact workflow.",
        "Supported ingredients: written specs/plans, test-in-prompt, independent review; METR shows self-reported speedups are unreliable, so measure it.",
    ],
    "hypothesis": "Close to the heavier methods on pass rate at much lower cost; if so, the extra ceremony is not paying for itself.",
    "axes": {
        "Lifetime / authority": "Spec-first",
        "Formality": "Free prose",
        "Pre-code gates": "1 (interview)",
        "Verification": "Subagent checks every requirement",
        "Traceability": "None",
        "Persistent context": "CLAUDE.md",
        "Change model": "New spec per task",
        "Agent roles": "Builder + review subagent",
    },
    "sources": [
        {"label": "Claude Code best practices", "url": "https://code.claude.com/docs/en/best-practices"},
    ],
}
