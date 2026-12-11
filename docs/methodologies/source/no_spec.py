METHOD = {
    "order": 10,
    "id": "no-spec",
    "short": "No-spec control",
    "name": "No-spec control",
    "tagline": "The task text, one prompt, the same agent — the control every method has to beat.",
    "version": "—",
    "origin": "Benchmark control arm.",
    "source_url": "—",
    "cluster": "baseline",
    "level": "No spec.",
    "status": "Benchmark arm 10 — control.",
    "summary": (
        "The agent receives the visible task brief and the shared project facts in one prompt and builds directly. It may ask "
        "the simulated stakeholder questions, exactly like the other arms, so that spec methods do not win just by having an "
        "information channel the control lacks. Any benefit a methodology shows is measured against this arm."
    ),
    "philosophy": [
        "Isolates whether any spec process helps at all.",
        "Same agent, model, task, budget, isolation and stakeholder access as every other arm.",
        "No added files beyond the shared CLAUDE.md with project facts.",
    ],
    "when_to_use": [
        "Always included in a sweep; also run twice on the same tasks to measure pure rerun noise (A/A test).",
    ],
    "steps": [
        {"name": "Prompt", "command": "<task brief>", "does": "Visible brief + shared project facts in one prompt.", "outputs": "—", "gate": ""},
        {"name": "Build", "command": "(same session)", "does": "Agent builds directly; may ask the stakeholder questions.", "outputs": "Code, tests", "gate": "Questions (optional)"},
    ],
    "artifacts": [
        {"path": "CLAUDE.md", "what": "Shared project facts, identical in content to what every other arm receives."},
    ],
    "example": {
        "title": "The whole prompt",
        "lang": "text",
        "code": """
Add due dates to tasks. `todo add <title> --due YYYY-MM-DD` stores an optional
due date and `todo list --overdue` shows tasks that are overdue.
You may ask the product owner questions before you start.
""",
    },
    "manual": [
        "Give the agent the task and let it work.",
    ],
    "gates": [
        {"gate": "Questions (if the agent asks)", "sim": "Answered by the same stakeholder from the same hidden brief."},
    ],
    "headless": {
        "install": ["# nothing"],
        "template": ["CLAUDE.md with the shared project facts."],
        "run": [
            "`claude -p \"<task brief>\"` with stakeholder answers on resumed turns if the agent asks.",
            "Score with hidden tests.",
        ],
        "caps": ["Same turn, time and cost budget as every arm."],
        "deviations": ["None."],
    },
    "strengths": ["Cheapest and fastest; defines the floor."],
    "weaknesses": ["Ambiguity is resolved silently unless the agent asks."],
    "evidence": [
        "Uvik benchmark control: 36/50 merged (72%), $2.43 per merge, 29 min median, 0.86 defects per merge.",
        "Ambig-SWE: models rarely ask clarifying questions unless prompted; asking recovers 54–89% of full-spec performance.",
    ],
    "hypothesis": "Lowest cost and time; lower pass rate mainly on tasks with planted ambiguity and multi-file scope.",
    "axes": {
        "Lifetime / authority": "None",
        "Formality": "Task text only",
        "Pre-code gates": "0 (optional questions)",
        "Verification": "Whatever the agent does by default",
        "Traceability": "None",
        "Persistent context": "CLAUDE.md",
        "Change model": "—",
        "Agent roles": "Single agent",
    },
    "sources": [
        {"label": "Evaluation report (this repo)", "url": "../research/reports/Evaluating%20SDD%20methodologies.md"},
    ],
}
