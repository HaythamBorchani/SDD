METHOD = {
    "order": 8,
    "id": "prp",
    "short": "PRP",
    "name": "PRP / context engineering",
    "tagline": "One dense document — requirements, curated codebase context and executable validation commands — then implement until the gates pass.",
    "version": "Cole Medin template, last push 2026-03-16 (pin a commit); Wirasm original, pushed 2026-10-02 (no releases)",
    "origin": "PRP concept by Rasmus Widing (`Wirasm/PRPs-agentic-eng`, 2025-06-21); packaged by Cole Medin (`coleam00/context-engineering-intro`, 2025-07-02).",
    "source_url": "[context-engineering-intro](https://github.com/coleam00/context-engineering-intro) · [PRPs-agentic-eng](https://github.com/Wirasm/PRPs-agentic-eng)",
    "cluster": "execution",
    "level": "Spec-first: one PRP per feature.",
    "status": "Benchmark arm 8 — Cole Medin's template at a pinned commit (one PRP variant only).",
    "summary": (
        "“PRP = PRD + curated codebase intelligence + agent/runbook.” Instead of a chain of documents, the unit of work is one "
        "context-dense Product Requirement Prompt in three layers: context (docs, files, gotchas), patterns (examples to follow) "
        "and validation (commands that must pass). In Cole Medin's packaging the human writes `CLAUDE.md` and an `INITIAL.md` "
        "feature request with examples; `/generate-prp` researches the codebase and docs and writes the PRP with a 1–10 confidence "
        "score; `/execute-prp` implements it and loops on the validation gates (tests, lint) until they pass."
    ),
    "philosophy": [
        "Context engineering over prompt engineering: give the agent everything it needs in one document.",
        "Three layers: **Context**, **Patterns** (reference code in `examples/`), **Validation** (executable commands).",
        "Research before writing: the PRP generator reads the codebase and external docs.",
        "A self-assessed **confidence score** (1–10) signals whether one-pass implementation is likely.",
        "Validation is executable: implementation loops until the commands exit 0.",
    ],
    "quote": {"text": "PRP = PRD + curated codebase intelligence + agent/runbook.", "source": "Wirasm/PRPs-agentic-eng README"},
    "when_to_use": [
        "Features where the main risk is missing context (libraries, patterns, gotchas).",
        "Projects with good example code and fast test/lint commands to use as gates.",
        "Light on human gates; not designed for formal requirements or traceability.",
    ],
    "steps": [
        {"name": "Global rules", "command": "CLAUDE.md", "does": "Project-wide conventions and rules for the agent.", "outputs": "`CLAUDE.md`", "gate": ""},
        {"name": "Feature request", "command": "INITIAL.md + examples/", "does": "FEATURE, EXAMPLES, DOCUMENTATION, OTHER CONSIDERATIONS; reference code in `examples/`.", "outputs": "`INITIAL.md`", "gate": ""},
        {"name": "Generate PRP", "command": "/generate-prp INITIAL.md", "does": "Researches codebase and docs; writes the PRP from `prp_base.md` with validation gates and a confidence score.", "outputs": "`PRPs/<feature>.md`", "gate": "Review the PRP (informal)"},
        {"name": "Execute PRP", "command": "/execute-prp PRPs/<feature>.md", "does": "Implements the plan and loops on the validation commands until they pass.", "outputs": "Code, passing gates", "gate": ""},
    ],
    "artifacts": [
        {"path": "CLAUDE.md", "what": "Global rules."},
        {"path": "INITIAL.md", "what": "Feature request: FEATURE, EXAMPLES, DOCUMENTATION, OTHER CONSIDERATIONS."},
        {"path": "examples/", "what": "Reference code the PRP points to as patterns."},
        {"path": "PRPs/templates/prp_base.md", "what": "Template the generator fills."},
        {"path": "PRPs/<feature>.md", "what": "The PRP: goal, context and references, implementation blueprint, validation gates, confidence score."},
    ],
    "example": {
        "title": "INITIAL.md",
        "lang": "markdown",
        "code": """
## FEATURE:
Tasks can have an optional due date (YYYY-MM-DD). `todo list --overdue`
shows only tasks whose due date is before today. Invalid dates are rejected.

## EXAMPLES:
- examples/cli_command.py — how existing commands parse options and print tables
- examples/test_cli.py — CLI test pattern with a temporary data file

## DOCUMENTATION:
- Python datetime.date.fromisoformat

## OTHER CONSIDERATIONS:
- Tasks without a due date are never overdue.
- Validation gates: `pytest -q` and `ruff check .` must pass.
""",
    },
    "manual": [
        "Write CLAUDE.md with your project rules.",
        "Collect good example code in `examples/`.",
        "Write INITIAL.md: the feature, the examples to follow, docs to read, gotchas.",
        "Run `/generate-prp INITIAL.md`; read the PRP and its confidence score; add missing context if the score is low.",
        "Run `/execute-prp` on the PRP; it loops until the validation commands pass.",
    ],
    "gates": [
        {"gate": "PRP review (informal)", "sim": "Approve as written; record the confidence score as a metric."},
        {"gate": "Content of INITIAL.md", "sim": "Written by the harness from the visible task brief and shared facts, identical structure for every task."},
    ],
    "headless": {
        "install": [
            "git clone https://github.com/coleam00/context-engineering-intro && git -C context-engineering-intro checkout <pinned-commit>",
            "# copy .claude/commands/ and PRPs/templates/ into the template",
        ],
        "template": [
            "`.claude/commands/generate-prp.md` and `execute-prp.md` from the pinned commit.",
            "`PRPs/templates/prp_base.md`.",
            "CLAUDE.md with the shared project facts; `examples/` from the task's starter repo (empty for greenfield).",
        ],
        "run": [
            "Harness writes INITIAL.md from the visible brief.",
            "`claude -p \"/generate-prp INITIAL.md\"`; simulated approval.",
            "Fresh `claude -p \"/execute-prp PRPs/<feature>.md\"`.",
            "Score with hidden tests.",
        ],
        "caps": [
            "One PRP variant only (Cole Medin); Wirasm's stores artifacts outside the repo (`~/.prp/`), which complicates isolation.",
            "Validation loop capped.",
        ],
        "deviations": [
            "INITIAL.md written by the harness rather than a human author.",
            "Cole Medin's repo has been inactive since March 2026; Wirasm's is the maintained original.",
        ],
    },
    "strengths": [
        "Single artifact: easy to read and review.",
        "Research step front-loads codebase context.",
        "Executable validation gates close the loop automatically.",
        "Confidence score is a cheap self-assessment signal.",
    ],
    "weaknesses": [
        "Few human gates; ambiguity may be resolved silently.",
        "No traceability or persistent spec.",
        "Packaging variant is stale; maintained variant is harder to isolate.",
        "Quality depends on the examples the human provides.",
    ],
    "evidence": [
        "No quantitative evaluation found.",
        "Adjacent: context files help efficiency but not reliably correctness (Gloaguen et al.; Lulla et al.); executable validation is a supported ingredient.",
    ],
    "hypothesis": "Competitive pass rate at lower intervention count; weaker on tasks with planted ambiguity that needs a question.",
    "axes": {
        "Lifetime / authority": "Spec-first",
        "Formality": "Dense structured prompt",
        "Pre-code gates": "Informal PRP review",
        "Verification": "Executable validation loop",
        "Traceability": "None",
        "Persistent context": "CLAUDE.md + examples/",
        "Change model": "New PRP per feature",
        "Agent roles": "Single agent",
    },
    "sources": [
        {"label": "coleam00/context-engineering-intro", "url": "https://github.com/coleam00/context-engineering-intro"},
        {"label": "Wirasm/PRPs-agentic-eng", "url": "https://github.com/Wirasm/PRPs-agentic-eng"},
    ],
}
