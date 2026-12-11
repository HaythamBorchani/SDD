# Roadmap

> Part of the project constitution (with `mission.md` and `tech-stack.md`).
> The WHEN: features in order. Only one feature is "current" at a time.
> Revisited after every feature (see Replanning below).

Each row is one small piece of work: one branch, one OpenSpec change (or one document for research rows), one merge.
The agent works through rows autonomously (see `AGENTS.md`); the owner reviews through `docs/index.html`.

## Phase 1 — Research and documentation (no code)

Everything needed to benchmark is written down before any harness code exists.

| Order | Feature                                                                                       | Status  | Output |
|-------|-----------------------------------------------------------------------------------------------|---------|----------------------|
| 1.1   | Literature review of SDD methodologies: a detailed, usable workflow for each method            | done    | `docs/research/reports/` |
| 1.2   | Research on how to evaluate SDD methodologies: metrics, benchmark design, statistics, validity | done    | `docs/research/reports/` |
| 1.3   | Methodology dossiers: one document per methodology to benchmark (Markdown, HTML and slides). Each gives the pinned version, workflow step by step, artifacts, human gates, and exactly how to run it headless with the fixed agent (files to install, prompts per step, gate policy) | done | `docs/methodologies/` |
| 1.4   | Benchmark harness options: document Harbor, Inspect AI and a custom runner (isolation, agent support, multi-step tasks, cost) and pick one. Decided: Harbor + Claude Agent SDK driver; stakeholder outside the container; local Docker first | done | `docs/harness/`, `docs/decisions/` |
| 1.4b  | Ready-to-use templates: every method installable at its pinned version with one command, plus a prompt sheet per method | done | `methodologies/` |
| 1.5   | Evaluation protocol: task suite design, metrics, simulated stakeholder, runs per cell, analysis plan, pilot plan and budget; settle the open decisions from 1.2 | current | `docs/protocol.md` |
| 1.6   | Pick the first two methodologies to benchmark and replan Phases 2–4                            | planned | —                    |

**Phase 1 is done when** every methodology to benchmark has a dossier, the harness is chosen,
and the evaluation protocol is written.

## Phase 2 — Benchmark two methodologies (MVP)

Provisional until 1.6. The two methodologies are chosen in 1.6.

| Order | Feature                                                                                  | Status  | Change |
|-------|------------------------------------------------------------------------------------------|---------|-------------|
| 2.0   | **Owner action:** install Docker Desktop (Linux containers) and provide an Anthropic API key for paid runs | planned | — |
| 2.1   | Project skeleton: uv package, CLI, schemas for methodology `meta.yaml` and Harbor tasks, `validate` command | planned | —           |
| 2.2   | Harness spikes (host stakeholder reachable from a custom Harbor agent; Spec Kit questions through the SDK), then the custom Harbor agent + methodology driver, budgets, fake agent, run records | planned | — |
| 2.3   | The two methodologies as templates, following their dossiers                              | planned | —           |
| 2.4   | Pilot tasks (2–3) with visible brief, hidden brief and hidden acceptance tests             | planned | —           |
| 2.5   | Simulated stakeholder answering from the hidden brief; intervention logging                | planned | —           |
| 2.6   | Scoring and report: metrics and analysis from the protocol                                 | planned | —           |
| 2.7   | Noise baseline (same setup run twice) and first benchmark of the two methodologies         | planned | —           |

**MVP is done when** the two methodologies are benchmarked on the pilot tasks with the repetitions the protocol
requires, and the report shows every protocol metric with uncertainty, with every feature tested.

## Phase 3 — Benchmark the other methodologies

| Order | Feature                                                                              | Status | Notes                                 |
|-------|--------------------------------------------------------------------------------------|--------|---------------------------------------|
| 3.1   | Remaining methodology templates, one feature each, from their dossiers                | idea   | List and order fixed in 1.6           |
| 3.2   | Full task suite: greenfield, brownfield, multi-feature chains, controlled ambiguity   | idea   | Size from the protocol                |
| 3.3   | Full benchmark and analysis report across all methodologies                           | idea   |                                       |
| 3.4   | Upstream tracking: `check-upstream` flags changed sources in `meta.yaml`              | idea   |                                       |

## Phase 4 — Our own methodology

| Order | Feature                                                                         | Status | Notes |
|-------|---------------------------------------------------------------------------------|--------|-------|
| 4.1   | Hybrid methodology designed from the results, benchmarked against the others    | idea   |       |
| 4.2   | Second agent (e.g. OpenCode) as a robustness check                              | idea   |       |

## Backlog / parking lot

Ideas that are NOT planned. Moving one into a phase needs a change to `mission.md` scope first.
Ideas that need research get a dated note in `backlog/`.

- Scheduled weekly upstream check (cloud scheduled task) that opens an issue on changes.
- Model as a second axis (same methodology, different models).
- Small human calibration study for the simulated stakeholder.

## Replanning (after every feature)

- [ ] `CHANGELOG.md` updated on the feature branch (`changelog` skill) and included in the PR.
- [ ] Feature PR reviewed and merged into `main`; feature branch deleted.
- [ ] Mark the finished feature `done` and the next one `current`.
- [ ] Did implementation reveal a rule for `tech-stack.md`? Add it.
- [ ] Does `mission.md` still describe what we're building? Adjust scope if needed.
- [ ] Did the shipped code differ from its spec? Update the spec to match reality.
- [ ] Are the next features still in the right order and still needed?
- [ ] Draft the next feature spec folder (`feature-spec` skill), then run `clarify-spec` on it. Don't implement yet.
