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
| 1.5   | Evaluation protocol: task suite design, metrics, simulated stakeholder, runs per cell, analysis plan, pilot plan and budget; settle the open decisions from 1.2 | done | `docs/protocol.md` |
| 1.6   | Pick the first two methodologies to benchmark and replan Phases 2–4. Decided: Spec Kit + OpenSpec vs no-spec | done | `docs/decisions/2026-12-23-first-methods.md` |

**Phase 1 is done when** every methodology to benchmark has a dossier, the harness is chosen,
and the evaluation protocol is written.

## Phase 2 — Benchmark two methodologies (MVP)

Arms: GitHub Spec Kit v1.5.0, OpenSpec v2.3.0 and the no-spec baseline (decision 2026-12-23). Runs bill the owner's
Claude Code plan and the owner launches each batch (decision 2026-12-11, agent billing).

| Order | Feature                                                                                  | Status  | Change |
|-------|------------------------------------------------------------------------------------------|---------|-------------|
| 2.0   | **Owner action:** install the Claude Code CLI and `uv`, run `claude setup-token`, and install Docker Desktop (Linux containers) | current | — |
| 2.1   | Project skeleton: uv package, CLI, schemas for methodology `meta.yaml` and Harbor tasks, `validate` command | done    | `add-validate-command` |
| 2.1b  | Docker-free local pilot (accepted by the owner 2026-12-23): `sddbench pilot run/report`, each arm in a fresh temp folder, `claude -p` on the owner's token, hidden tests run afterwards; one task, no stakeholder. A smoke test, not evidence | done | `add-local-pilot-runner` |
| 2.2a  | Methodology driver (Docker-free): `plan` backend moved into `driver/`, stakeholder interface (fixed reply, HTTP client), questions answered at every step, approval and review gates, caps (8 corrective, third rejection, 60 stakeholder turns), exchange log in run records; the pilot runs through it | done | `add-methodology-driver` |
| 2.2b  | Harness spikes (host stakeholder reachable from a custom Harbor agent; how Spec Kit asks its questions, which the first pilot transcripts may already show), then the custom Harbor agent around the driver, the `api` backend, token redaction, Harbor run records. Needs Docker (row 2.0) | planned | — |
| 2.3   | Spec Kit, OpenSpec and the no-spec baseline baked into run images at their pins, following their dossiers | planned | —           |
| 2.4   | Pilot tasks: 2 development + 6 pilot items (one a 3-step chain) with visible brief, hidden fact brief and hidden acceptance tests, per protocol §4 | planned | —           |
| 2.5   | Simulated stakeholder answering from the hidden brief; intervention logging                | planned | —           |
| 2.6   | Scoring and report: metrics and analysis from the protocol                                 | planned | —           |
| 2.7   | Stage 0 smoke test (2 episodes), then the Stage 1 pilot: 3 arms × 8 items × K=3 (72 episodes), launched by the owner | planned | —           |

**MVP is done when** the two methodologies are benchmarked on the pilot tasks with the repetitions the protocol
requires, and the report shows every protocol metric with uncertainty, with every feature tested.

## Phase 3 — Benchmark the other methodologies

| Order | Feature                                                                              | Status | Notes                                 |
|-------|--------------------------------------------------------------------------------------|--------|---------------------------------------|
| 3.1   | Remaining methods as harness arms, one feature each, from their dossiers              | idea   | Order: Superpowers, Pocock, Kiro, BMAD, PRP, Anthropic, DLAI template, AI-DLC; screening may cut |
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
