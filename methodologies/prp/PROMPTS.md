# PRP (Product Requirement Prompts): prompt sheet

Rules + examples + feature request → a research-heavy PRP → execute until validation passes.
Dossier: [docs/methodologies/prp.md](../../docs/methodologies/prp.md).

```bash
python methodologies/instantiate.py prp <your-repo> [--agent opencode]
```

Fetches `generate-prp`, `execute-prp`, `prp_base.md`, `INITIAL.md` and `INITIAL_EXAMPLE.md` from
coleam00/context-engineering-intro at `a2d84b0` (MIT). It adds a stack-neutral rules file and `examples/`.

## 1. Global rules

Edit the rules file (`CLAUDE.md` or `AGENTS.md`). **You check** that every rule is true for this project.

## 2. Feature request

Fill in `INITIAL.md` (see `INITIAL_EXAMPLE.md`): FEATURE, EXAMPLES, DOCUMENTATION, OTHER CONSIDERATIONS.
Put example code in `examples/`.

## 3. Generate PRP

> /generate-prp INITIAL.md

**Produces** `PRPs/<feature>.md` with a 1–10 confidence score. **You check**: read it. If the score is low,
add the missing context to `INITIAL.md` and regenerate.

## 4. Execute PRP

> /execute-prp PRPs/due-dates.md

**Produces** code, iterating until the PRP's validation commands pass. **You check** the final diff.
