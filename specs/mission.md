# Mission

> Part of the project constitution (with `tech-stack.md` and `roadmap.md`).
> The WHY of the whole project. Changes rarely, and only deliberately.

## What we are building

**SDD Bench** is a library of spec-driven development (SDD) methodologies, packaged as templates you can
drop into a project, plus a harness that benchmarks them quantitatively. It runs the same coding agent
on the same tasks under each methodology and reports which one delivers working software most reliably
and at the lowest cost. It also tracks new methodologies and new upstream versions of the ones already included.

## Who it is for

- **Primary user:** the repo owner, choosing an SDD methodology for real projects, or designing a new one
  based on evidence, not anecdotes.
- **Secondary user:** other developers who want to rerun the benchmark or add their own methodology.

## Problems we solve

1. There are many SDD methodologies (DeepLearning.AI course template, Matt Pocock's workflow, GitHub Spec Kit, …)
   and claims about them are anecdotal → the same agent, model and tasks are run under each one and the outcomes measured.
2. Methodologies come as prose, scattered across blog posts and repos → each one becomes a versioned,
   self-contained template with metadata in `methodologies/<name>/`.
3. Methodologies evolve quickly → upstream sources are recorded and checked for changes, and new candidates are logged.
4. Methodologies stop at human approval gates, which blocks automation → a simulated stakeholder answers
   from a hidden brief, and every exchange is counted.

## Principles (apply these when a spec is ambiguous)

1. **Fair comparison.** Only the methodology varies within a sweep: same agent, model, task, budget and isolation.
   Any difference is recorded in the run's metadata.
2. **Hidden ground truth.** The agent never sees the acceptance tests or the detailed brief; scores come from them.
3. **Reproducible and auditable.** Every run stores its inputs, versions, full transcript and raw metrics.
   Any reported number can be traced back to the runs it came from.
4. **Report variance, not just means.** Each combination runs several times; results show spread and sample size.
5. **Faithful templates.** A methodology template follows its upstream source. Our adaptations are listed in its `meta.yaml`.
6. **Small, finished increments.** Each feature is shippable and fully tested on its own.

## In scope

- Methodology templates under `methodologies/`, including a "no spec" baseline.
- A task suite: product brief (visible), detailed brief and acceptance tests (hidden), and a starting repo where needed.
- A runner that executes methodology × task × repetition in isolated workspaces through an agent adapter
  (Claude Code first).
- A simulated stakeholder for clarification questions and approval gates.
- Metrics: hidden-test pass rate, cost (tokens and $), wall time, interventions, lint/complexity, regressions, spec size.
- Static comparison reports (Markdown/HTML).
- Upstream tracking of methodology sources.

## Out of scope (until this file says otherwise)

- Building our own coding agent.
- A public leaderboard, hosted service or web UI.
- Benchmarking models (the model is held fixed per sweep; changing it is a separate, later axis).
- Large real-world codebases as tasks.

## Success looks like

- One command runs a sweep and produces a comparison table with mean ± spread for every metric.
- At least 4 methodologies × 3 tasks × 3 repetitions benchmarked with the same agent and model.
- A data-backed recommendation: adopt one methodology, or a documented hybrid of them.
- Adding a methodology or task takes one folder and no harness code changes.
- A new contributor (human or agent) can ship a feature by reading only `specs/`.
