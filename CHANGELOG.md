# Changelog

What shipped, grouped by date, newest first. Updated on each feature branch before merging
(`changelog` skill). New dates are added at the top; existing entries are never rewritten.

<!--
Format for a new date (copy above the newest date):

## YYYY-MM-DD

### <Feature name> — `specs/YYYY-MM-DD-<feature-name>/`

- One bullet per meaningful change, in plain words (what a user or developer can now do).

**Deviations from spec:** where the shipped code differs from requirements.md / plan.md, and why.
**Lessons → constitution:** rules proposed for tech-stack.md / mission.md because of this feature.
**Next:** follow-ups, tech debt or questions for the next feature spec.

Omit any bold line that has nothing to say. Work not tied to a feature goes as plain bullets
directly under the date heading.
-->


## 2026-12-23 (methodology driver)

### Methodology driver — `openspec/changes/archive/2026-12-23-add-methodology-driver/`

- New `src/sddbench/driver/`, the only code that talks to the agent. The headless Claude Code call moved here
  from the pilot.
- **Stakeholders plug in through one interface:**
  - a fixed-reply stakeholder, which is the pilot's policy and the protocol's rubber-stamp control;
  - an HTTP client for the stakeholder service that row 2.5 will build. It posts the gate request as JSON and
    reads the reply as JSON.
- **The driver loop:**
  - answers the agent's questions through the stakeholder at every step;
  - at approval gates, sends the files changed so far for approval (100 KB per file, 400 KB per request) and
    returns each rejection to the agent as a correction;
  - logs review gates without calling anyone;
  - enforces the protocol's caps: 8 corrective interventions, a third rejection at one gate, 60 stakeholder
    turns, plus the wall-time and cost caps;
  - treats an unreachable stakeholder as an infrastructure failure.
- Headless steps take `gate: continue | approval | review`. Spec Kit's Specify and Plan, and OpenSpec's Propose,
  are approval gates.
- The pilot runs through the driver with the fixed reply, and its agent calls are unchanged. Run records gain
  the exchange log and counts of stakeholder turns and corrective interventions. Older records still load.
- 19 new tests; ruff and `mypy --strict` clean.

**Deviations from spec:** none. Against the protocol's gate table, questions are handled at every step rather
than as a per-phase action. The third-rejection rule counts rejections per gate until reason codes exist. Both are
recorded in `docs/protocol.md` §5.
**Next:** row 2.2b needs Docker. The first live pilot transcripts will show whether Spec Kit asks its questions as
text or through the question tool.

## 2026-12-23 (validate command)

### Folder schemas and `sddbench validate` — `openspec/changes/archive/2026-12-23-add-validate-command/`

- `uv run sddbench validate` checks every methodology and task folder and prints one line per folder: ok, or each
  problem. It exits non-zero when any folder is invalid. It never starts an agent or Docker.
- Methodology `meta.yaml` files are checked against a strict schema. Unknown keys are errors. The checks cover the
  id against the folder name, the dossier, copied template files, a prompt-sheet section for every phase, and
  the headless steps (first step in a new session, repeat loops with an end text).
- Task folders are checked against Harbor's layout: `task.toml` (id, project facts, positive timeouts; Harbor's
  other settings are allowed), `instruction.md`, `environment/Dockerfile`, `tests/test.sh`, and gap-free
  `steps/step-N/`.
- The pilot task is now a complete Harbor task. It has a Python 3.12 + pytest Dockerfile and a verifier that
  writes the hidden-test pass fraction as the reward (1 on the reference solution, 0 on an empty workspace).
- The pilot reads headless steps and `task.toml` through the same schemas.
- `.gitattributes` keeps LF line endings for shell scripts and Dockerfiles, which break in Linux containers
  with CRLF.
- 44 new tests; ruff and `mypy --strict` clean.

**Deviations from spec:** none. The design first had the pilot parse the whole `meta.yaml` strictly. That would
have rejected the minimal arm files in the existing pilot tests, so the pilot checks only the headless section,
and the full check is left to `validate`.
**Lessons → constitution:** `methodologies/instantiate.py` keeps its own lighter checks so it stays standalone.
A test makes sure it rejects the same broken examples as the schema.
**Next:** row 2.2 (Harbor spikes and the custom agent). The owner can run the pilot whenever the token is set.

## 2026-12-23 (local pilot runner)

### Local pilot runner — `openspec/changes/archive/2026-12-23-add-local-pilot-runner/`

- First harness code: the `sddbench` package with `sddbench pilot run` and `sddbench pilot report`. A run installs
  Spec Kit, OpenSpec or the no-spec baseline into a fresh temp folder, drives its steps with `claude -p` on the
  owner's subscription token (the API key is removed), answers any question with one fixed approval, scores the
  result with hidden tests in a separate copy, and writes one JSON record. Without `--live` it only prints the plan
  and an estimate.
- The arms' headless steps live in their `meta.yaml` (new `headless` section), so adding an arm needs no code.
- First pilot task, `tasks/todo-due-dates/`: a fixed CLI contract, 15 hidden black-box tests and a reference
  solution they pass on.
- Transcripts are scanned for any tool call naming the task folder; such runs are marked contaminated.
- Owner guide: `docs/pilot.md` (setup, commands, safety, reading the report), linked from the hub.
- 44 new tests on a fake Claude CLI; ruff and `mypy --strict` clean.

**Deviations from spec:** none. While scoring an empty workspace, one hidden test turned out to pass with no code at
all (a missing module also exits with code 1); it now checks that `add` works first.
**Lessons → constitution:** prompts go to `claude -p` on standard input, because npm's Windows `.cmd` shim mangles
multi-line arguments. Python 3.11 is accepted until `uv` provides 3.12.
**Next:** the owner installs the Claude Code CLI and `uv`, runs `claude setup-token`, and launches the first runs
(roadmap 2.0); the measured plan usage per run then sizes Stage 1.

## 2026-12-23 (first methods)

- Picked the first two methods to benchmark: GitHub Spec Kit v1.5.0 and OpenSpec v2.3.0, against the no-spec
  baseline (`docs/decisions/2026-12-23-first-methods.md`). They are the widest heavy-vs-light contrast, both were
  arms in the Uvik benchmark, and both install with their own pinned installers.
- Replanned the roadmap: Phase 2 rows now name these arms and the 72-episode pilot on the owner's plan; row 2.0
  lists the owner's installs (Claude Code CLI, `uv`, `claude setup-token`, Docker Desktop). A Docker-free local
  pilot is proposed as row 2.1b for the owner to accept or drop. Phase 3 fixes the order of the other eight arms.

**Lessons → constitution:** this repo is built with OpenSpec, a benchmarked arm; recorded as a threat with the
protocol's mitigations.

## 2026-12-22 (protocol update)

- Updated the evaluation protocol (`docs/protocol.md`) with the cost study's changes: the separate A/A stage is
  folded into the pilot (Stage 0 is now a 2-episode smoke test), Stage 0 measures how much of the owner's plan
  limit one episode uses, and Stage 3 gets a pre-registered sequential stopping rule. Phase 2 drops from 92 to
  74 episodes (about $610 on Opus 5.5, $300 on Sonnet 5.5, or $0 extra on the owner's plan).
- AI-DLC is listed as a candidate arm (eleven arms in all), and the no-screening Phase 3 row is repriced for it.
- The intervention cap now counts only corrective interventions (rejections, corrections). Questions and
  approvals a method asks for are counted and priced but not capped, so gate-heavy methods are not cut off by
  design; a 60-turn guard stops runaway loops.

**Deviations from spec:** none.

## 2026-12-22 (AI-DLC)

- Added AWS AI-DLC (AI-Driven Development Life Cycle) v2.12.0 as a tenth method: a dossier (Markdown, HTML,
  slides) and a template, `python methodologies/instantiate.py aidlc <repo>`, which runs the upstream
  `aidlc config` and pins the project to 2.12.0. The benchmark arm uses the Classic profile (Inception and
  Construction, ending at Build and Test), with Express as its gate-free ablation.
- It is a candidate arm only; row 1.6 decides whether it is benchmarked.

**Lessons → constitution:** AI-DLC's gates need a recorded human turn. The row 2.2 harness spike must also check
whether answers given through the Agent SDK's question picker count as one, or whether the stakeholder has to
reply as a plain user turn.

## 2026-12-16

- Added self-hosting to the cost study, after the owner asked about running the agent locally or in Google Cloud
  at no cost.
  - The laptop can't run a useful model.
  - A Google Cloud GPU serving Qwen 3.8 27B costs about as much as the DeepSeek API, for a weaker model.
  - It is free only with Google's $300 trial credit (GPU quota needs a paid-account upgrade) or the TPU Research
    Cloud.
  - The Gemini CLI free tier is noted but rejected for scoring, because it changes the agent.

## 2026-12-13 (feature ideas)

- Brainstormed 14 features that get evidence without the full benchmark harness, after the owner flagged it as
  likely too costly and unrealistic (`backlog/2026-12-13-feature-ideas.md`, visual summary in
  `docs/feature-ideas.html`). Each is rated on cost, effort, strength of evidence and value today.
- Recommended: measure real work from Claude Code transcripts, score specs, and keep a small benchmark without
  Docker; add method-enforcing hooks and an upstream tracker as quick wins. Nothing is on the roadmap yet;
  adopting it would change the mission's scope.
- The hub now renders dated `backlog/` notes and links the ideas page.

## 2026-12-11

- Wrote the project constitution: SDD Bench, a library of spec-driven development methodologies packaged as templates plus a harness to benchmark them with a fixed coding agent.
- Added a literature review of SDD methodologies and a research report on how to evaluate them, with their research notes (`docs/research/`).
- Added methodology dossiers for nine methods and a no-spec control as Markdown, HTML documents and slides, generated from `docs/methodologies/source/` by `build.py`.

**Deviations from spec:** the research and dossier phases ran without feature spec folders; their outputs live in `docs/` as the roadmap rows state.
**Lessons → constitution:** consider a rule that documentation-only roadmap phases need no requirements/plan/validation folder.
**Next:** review the research (roadmap 1.1–1.3), then document benchmark harness options (1.4) and the evaluation protocol (1.5).

## 2026-12-11 (later)

- Chose the benchmark harness: Harbor for tasks, containers, hidden-test scoring and chains, plus a Claude Agent SDK driver as a custom Harbor agent; the simulated stakeholder runs outside the container; the pilot runs on local Docker.
- Switched this repo's own workflow from the DeepLearning.AI course template to OpenSpec 2.3.0 in autonomous mode; the template is preserved at tag `dlai-template-v1`.
- Added the review hub `docs/index.html`, which renders every project document as HTML with working links (`python docs/build_docs.py`).
- Renamed the template dossier to "DeepLearning.AI course template".

**Deviations from spec:** none; decisions recorded in `docs/decisions/`.
**Lessons → constitution:** documentation rows skip the OpenSpec propose/apply steps (now in `AGENTS.md`).
**Next:** roadmap 1.5, the evaluation protocol. Owner action: install Docker Desktop before roadmap 2.2.

## 2026-12-11 (templates)

- Every methodology can now be installed into any repository at its pinned version with
  `python methodologies/instantiate.py <method> <your-repo> [--agent claude|opencode]`.
  The command checks prerequisites and existing files first, and writes nothing if a check fails.
- Each method has a prompt sheet (`methodologies/<method>/PROMPTS.md`) with the prompt to paste for each phase
  and what to check before moving on.
- Upstream files (Pocock, Superpowers, PRP, DLAI tag) are fetched at the pinned commit or tag. Spec Kit,
  OpenSpec and BMAD run their own installers. Kiro and the Anthropic workflow are written here as commands
  and templates.
- The dossiers, the hub and the README link to the templates. The first pytest suite has 54 tests.

**Deviations from spec:** none. Superpowers loads its bootstrap skill from the rules file instead of its
plugin hook; this is recorded in its `meta.yaml`.
**Lessons → constitution:** `tech-stack.md` layout now lists `instantiate.py` and `PROMPTS.md`.
Git-step placeholders must be resolved in every field, which a real install caught and a test now covers.
**Verified on the dev machine:** kiro, anthropic, no-spec, pocock, superpowers, prp, dlai-template and openspec,
installed for both agents. Not verified here: spec-kit (needs uv) and bmad (needs uv), whose prerequisite check
correctly refuses. BMAD's `npx skills add …#v7.2.1` step was run by hand and installs the skills.

## 2026-12-11 (GitHub Pages)

- The repository is public, and the review hub is published with GitHub Pages from `docs/` on `main`
  at https://haythamborchani.github.io/SDD/.
- Links from the hub to files outside `docs/` (constitution, AGENTS.md, CHANGELOG, prompt sheets' sources)
  now open on GitHub, so no published link breaks; `docs/.nojekyll` serves the files as they are.

**Deviations from spec:** none.
**Lessons → constitution:** none.

## 2026-12-13

- Studied the least-costly ways to run the benchmark (`docs/research/2026-12-13-benchmark-cost-options.md`).
  The study ranks 14 options by savings and validity cost, gives a way to size runs against the owner's plan
  limits, and recommends a path with $0 marginal cost: harness on the fake agent, pilot on the owner's plan,
  free research credits before Phase 3.
- Plan limits and prices were checked on Anthropic's pages. A claimed separate monthly pool for headless use
  could not be confirmed and is not relied on.
- Added hosted open-weight models to the cost study, after the owner asked why they had been dismissed.
  DeepSeek V4 Pro on DeepSeek's API would cost about $80–160 for Phase 2. It scores 96.4% on Vals.ai's
  SWE-bench Verified run, against Claude Opus 5's 97.0%, and it runs inside Claude Code through an
  Anthropic-compatible endpoint. It is recommended for screening and as a second-model check. Free tiers, and
  local models on the owner's laptop, stay rejected for scoring.
- `docs/cost-options.html` explains the options visually: a cost chart, verdict cards, a decision flow and the
  recommended path.

**Deviations from spec:** none.
**Lessons → constitution:** none yet. Protocol §9 and §10 edits wait for the review of PR #9.

## 2026-12-11 (protocol)

- Wrote the evaluation protocol (`docs/protocol.md`): fixed conditions for every arm, task rules and strata,
  the fact-brief stakeholder, primary and secondary metrics, the analysis model, the four stages with exit
  criteria, and a budget (Phase 2 about $730 on Opus 5.5, about $370 on Sonnet 5.5).
- Settled the ten open decisions from the evaluation report.
- Scored tasks will live in a separate private repository, because this repository is now public.
- WebSearch and WebFetch are denied to every arm, to prevent contamination.

**Deviations from spec:** the simulator defaults to a different Claude model rather than a different model
family (one API key); a second-family sensitivity run covers it when a second key is available.
**Lessons → constitution:** none yet. The analysis libraries are added to `tech-stack.md` with roadmap 2.6.
**Next:** roadmap 1.6, pick the first two methods and replan Phase 2 with the protocol's numbers.

## 2026-12-11 (plan billing)

- Benchmark runs use the owner's Claude Code plan, through a `claude setup-token` token, and the owner launches
  each batch. The simulated stakeholder stays automated.
- The driver gets two backends: Claude Code headless on the owner's plan, and the Agent SDK with an API key for
  anyone else.
- A run cut off by a usage limit counts as an infrastructure failure and is rerun.
- Dollar costs are still computed from tokens for comparison.

**Deviations from spec:** none. Decision recorded in `docs/decisions/2026-12-11-agent-billing.md`.
**Lessons → constitution:** `tech-stack.md` driver row lists both backends.
