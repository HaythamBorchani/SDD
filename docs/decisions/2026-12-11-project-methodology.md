# Decision: how this project itself is developed

**Date:** 2026-12-11 · **Status:** decided by the agent at the owner's request ("select a better SDD methodology for this project")

## Context

The repo started from the DeepLearning.AI course template. Its workflow has about eight human gates per feature:
interview, clarify answers, requirements approval, plan approval, deviation questions, validation report, changelog
approval, and merge. The owner found it too human-intensive and asked the agent to work with more autonomy.

## Decision

Develop SDD Bench with **OpenSpec v2.3.0 in autonomous mode**:

- The agent runs propose → validate → apply → archive on its own.
- Instead of stopping to ask, the agent records its assumptions in each proposal.
- The owner reviews once, through the HTML hub and the pull request.
- Project rules live in `openspec/config.yaml`: test-first task groups, assumptions recorded, no spec references in code, HTML hub updated. The constitution (`specs/mission.md`, `tech-stack.md`, `roadmap.md`) still sets direction.

## Why OpenSpec, from the methods we researched

| Method | Human gates before code | Fit for this project |
|---|---|---|
| DeepLearning.AI course template | about 8 | Too many gates (the reason for this decision) |
| Spec Kit | 2 formal + several Q&A stops | Heaviest Markdown and review load in the set |
| Kiro (reproduced) | 3 + one per task | Gate-heavy; the real tool is a proprietary IDE |
| Pocock's skills | 3–4, many grilling rounds | Human-intensive by design |
| BMAD v7 | 0–1 for small changes | Autonomous loop exists, but many concepts, and v7 was 11 days old |
| Superpowers | 2 | Strong TDD, but the spec is short-lived; no record of what the system does |
| Anthropic workflow | 1 | Light, but nothing persists across changes |
| **OpenSpec** | **1 behavioural stop, replaced here by recorded assumptions** | **Living specs suit a long project; strict validator; lowest drift and cost in the only comparison (vendor-run); works with Claude Code and OpenCode** |

OpenSpec's main gap is the lack of a test-first step. It is filled by the `tasks` rule in `openspec/config.yaml` and by the tech stack's testing rules.

## Consequences

- `AGENTS.md` describes the autonomous workflow.
- `CLAUDE.md` imports it for Claude Code; OpenCode keeps `opencode.json`.
- The OpenSpec skills are installed in `.agents/skills/` and `.claude/skills/`.
- The DLAI template's `feature-spec` and `clarify-spec` skills were removed. The full template is preserved at git tag `dlai-template-v1`, which is also the pin of its benchmark arm.
- Owner gates left: merging pull requests, paid benchmark runs, and anything published outside the repo.
- Using a benchmarked method to build the benchmark is a possible bias. It is recorded as a threat to validity for the protocol (roadmap 1.5).
