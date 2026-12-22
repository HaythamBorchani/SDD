# SDD Bench

A library of spec-driven development (SDD) methodologies for AI coding agents, packaged as templates,
plus a harness that benchmarks them quantitatively with a fixed agent, and tracks new ones.

**Goal:** find the best way to use coding assistants while keeping engineering and structured methodologies,
and avoid the risks of vibe coding.

**Start here: [haythamborchani.github.io/SDD](https://haythamborchani.github.io/SDD/)** (or open [`docs/index.html`](docs/index.html) locally). It is the review hub and links to everything:
- the methodology dossiers, as pages and slides;
- the ready-to-use templates and prompt sheets;
- the literature review and the evaluation research;
- the harness choice and the decisions;
- the roadmap and the constitution.

## What's in the repo

| Path | What it is |
|------|------------|
| `docs/index.html` | Review hub (generated; rebuild with `python docs/build_docs.py`) |
| `docs/methodologies/` | One dossier per benchmarked method: Markdown, HTML and slides, generated from `source/*.py` |
| `methodologies/` | Ready-to-use templates: `python methodologies/instantiate.py <method> <your-repo>`, then follow `<method>/PROMPTS.md` |
| `tests/` | pytest suite (`python -m pytest tests`) |
| `docs/research/` | Literature review and evaluation reports, with the research notes behind them |
| `docs/harness/`, `docs/decisions/` | Harness options and dated decision records |
| `specs/` | Constitution: `mission.md`, `tech-stack.md`, `roadmap.md` |
| `openspec/` | How this repo is developed: config, living specs, change proposals |
| `AGENTS.md`, `CLAUDE.md`, `opencode.json` | Agent entry points (Claude Code and OpenCode) |

## How this repo is developed

With [OpenSpec](https://github.com/Fission-AI/OpenSpec) in autonomous mode:
1. The agent proposes, implements and archives each roadmap item, recording its assumptions as it goes.
2. The owner reviews through the hub and the pull request.

See `AGENTS.md` and `docs/decisions/2026-12-11-project-methodology.md`.

The DeepLearning.AI course template this repo started from is preserved at the git tag
[`dlai-template-v1`](https://github.com/HaythamBorchani/SDD/tree/dlai-template-v1). It is also one of the benchmarked methods.

## Requirements

- **Docs:** Python 3.11+ (standard library only).
- **Development workflow:** Node 22.20+ and `npm install -g @fission-ai/openspec@2.3.0`.
- **Benchmark (from roadmap 2.x):** Docker Desktop with Linux containers, plus an Anthropic API key for paid runs.
