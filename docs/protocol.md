# Evaluation protocol

**Status:** decided by the agent under the owner's autonomy mandate · 2026-12-11 · Roadmap 1.5.
**Updated 2026-12-22:** the [cost study](research/2026-12-13-benchmark-cost-options.md)'s changes are folded in
(A/A stage merged into the pilot, plan capacity measured first, sequential stopping), AI-DLC is added as a candidate
arm, and the intervention cap now counts only corrective interventions.
**Based on:** [How to evaluate SDD methods](research/reports/Evaluating%20SDD%20methodologies.md) (the evidence and the reasons)
and the [harness decision](decisions/2026-12-11-harness.md).
This document states *what we will do*. The report explains *why*. Every number here is a starting value: the
Stage 0 and Stage 1 runs measure the real ones, and this document is updated in a dated commit before any
confirmatory run.

## 1. The question

> With the agent and model held fixed, how well does each methodology turn a fixed information budget into
> correct, durable change, and at what cost?

The comparison is always **paired**: every arm, the no-spec baseline included, runs on the same tasks, with the
same caps, the same stakeholder, and runs interleaved in time.

## 2. Arms

| Phase | Arms | Purpose |
|-------|------|---------|
| 2 (MVP) | no-spec baseline + the 2 methods picked in roadmap 1.6 | Validate the harness, measure noise and cost, estimate variance |
| 3 | baseline + every remaining method, cut by screening (§9) | The comparison |

Eleven arms are available: ten methods and the no-spec baseline. AWS AI-DLC was added on 2026-12-22 as a
candidate; it is the heaviest arm (about 8 stage gates before code in its Classic profile) and its engine refuses a
gate without a recorded human turn, which the roadmap 2.2 spike must check (§5).

Each arm is installed from its folder in `methodologies/` at its pinned version (`meta.yaml`). The run setup is
frozen in a dated commit before each stage. Any deviation from the real method is listed in `meta.yaml`
`deviations` and printed in the report.

## 3. Fixed conditions (identical for every arm)

| Item | Value | Notes |
|------|-------|-------|
| Agent | Claude Code CLI, one pinned version | Version recorded in every run record |
| Billing | The owner's Claude Code plan: a `claude setup-token` token, with `ANTHROPIC_API_KEY` unset in the container; batches launched by the owner ([decision](decisions/2026-12-11-agent-billing.md)) | Others rerunning the benchmark use an API key through the Agent SDK backend |
| Model | `claude-opus-5-5` (Claude Code's default) at Claude Code's default effort, if the plan allows it | Never tuned per arm. The model actually used is recorded in every run |
| Sampling | Defaults (temperature isn't settable on current models) | Recorded |
| Container | Fresh Linux container per run: 4 CPU, 8 GB RAM, separate hard kill limit | Harbor `task.toml` |
| Network | Outbound access only to the Anthropic API | Templates are installed into the image when it's built, so nothing is fetched during a run |
| Tools | Claude Code built-ins, **WebSearch and WebFetch denied** in every arm | Stops benchmark searching and contamination. PRP's "research the web" step is recorded as a deviation |
| Permissions | All tools allowed inside the container (it's the sandbox) | Same for all arms |
| Caps per item | 60 min wall time, US$15 token cost, 8 corrective interventions, 60 stakeholder turns | Hitting a cap ends the run, which is scored as it stands. The same caps for every arm; the cap-hit rate is reported per arm (§5) |
| Language | Python 3.12, pytest | One language keeps task building affordable (open decision 9) |

## 4. Tasks

### 4.1 Rules every task follows

1. **The interface is fixed, the internals are open.** The visible brief fixes the external contract: CLI syntax
   and output, HTTP routes and JSON shapes, or public function signatures. Everything behind it is the
   methodology's job (open decision 1).
2. **Hidden acceptance tests** check behaviour only through that contract. They are uploaded only after the
   agent finishes. Each test maps to one fact in the hidden brief.
3. **Planted ambiguity.** About two thirds of tasks carry 3–5 underspecified points. Each one is either a fact in
   the hidden brief that the tests check, or a stated default that the tests don't check. A few fully specified
   control tasks sit alongside.
4. **Quality gates before use.**
   - A human-hour estimate is recorded (target 1–8 h).
   - Two reviews of the tests.
   - The tests are checked against 2 independent reference solutions; any test that rejects a valid solution is
     rewritten.
   - A solvability check: a task that every arm fails is fixed or dropped.
5. **Written after the model's training cutoff and kept private.** The repository is public, so scored tasks
   live in a **separate private repository** (`sddbench-tasks`) mounted at run time. Only development and
   example tasks live in `tasks/` here. About 20% of tasks stay private permanently as a holdout for later
   models (open decision 10).

### 4.2 Strata

| Stratum | Construction | Scoring |
|---------|--------------|---------|
| Greenfield | Short brief, fixed contract, empty repo | Hidden end-to-end tests (property-based where it fits) |
| Brownfield | A feature added to a starter repo we control, or a FeatureBench-style removal of an existing feature; reference patch 200–1,000 lines | Hidden fail-to-pass and pass-to-pass tests |
| Evolution chain | A base feature plus 2 scripted change requests, at least one of which changes an earlier requirement; each step starts from the agent's own previous result | Each step's tests **plus all earlier tests** (regressions) |
| Control | As above, with no planted ambiguity | Same |

Each chain step is one **scored item**, nested in its chain for analysis.

### 4.3 Suite sizes

| Stage | Items | Mix |
|-------|-------|-----|
| Stage 0 | 2 development tasks | 1 greenfield, 1 brownfield |
| Stage 1 (Phase 2 pilot) | 8 items from 6 tasks | 2 greenfield, 3 brownfield, 1 chain × 3 steps; 1 of the 6 tasks is a control |
| Stage 3 (confirmatory) | about 30 fresh items | 6 greenfield, 10 brownfield, 4 chains × 3 steps, 2 controls |

## 5. Simulated stakeholder

The stakeholder answers the methodology's questions and plays its human gates. It runs **outside the
container** as a service the driver calls, so the hidden brief never enters the agent's filesystem.

| Rule | Value |
|------|-------|
| Hidden brief | Numbered atomic facts F1…Fn (requirements, constraints, edge cases, acceptance criteria), each marked must-have or not. No file paths, function names or design hints |
| Who may ask | **Every arm, the baseline included**, through the same channel and tool (open decision 5) |
| Answers | Only what was asked, from the brief, at most **2 facts per answer**. Otherwise: "I don't have that information; your call." It never proposes a design or code |
| Approvals | **Rubric approver** (open decision 4). A spec, plan or task list passes if it contradicts no fact and covers every must-have fact. A rejection returns a reason code and the fact IDs |
| Verify pass | A second call checks each reply against the disclosure rules. If a reply breaks them, it is regenerated once, then replaced by the fallback |
| Stop rules | At most 8 **corrective** interventions (rejections and corrections) per item, and a third rejection on the same issue ends the run. Questions and approvals a method's own workflow asks for are counted and priced (§6) but not capped, because gate count is part of the method; a guard of 60 stakeholder turns per item stops runaway loops |
| Model | `claude-sonnet-5-5`, pinned, fixed prompt, recorded in every run |
| Sensitivity | A rerun of about 25% of the grid with a second simulator: a non-Anthropic model if the owner provides a key, otherwise `claude-haiku-5-5`. Plus a **rubber-stamp** run on a small subset to bound how much the gates themselves matter |

**Recorded deviation:** the report recommends a simulator from a different model family than the agent's.
The default here is a different *model* from the same family, because it needs only one API key. The
second-family sensitivity run measures the effect if the owner provides a second provider's key.

**Gate mapping.** The driver reads each phase's `gate` from `meta.yaml` and turns it into one of four actions:

| Action | Stakeholder response |
|--------|----------------------|
| question | an answer |
| approval | the rubric |
| "go" or "continue" | automatic continue |
| per-task review | automatic continue; logged as an intervention of type review |

**As built (2026-12-23):** questions are answered after every step, not only at steps marked as questions,
because any step can end on one and every arm gets the same channel. Each headless step in `meta.yaml` carries
`gate: continue | approval | review` (default `continue`). The cap on a third rejection counts rejections per gate,
until the stakeholder returns reason codes that identify "the same issue" (row 2.5).

Every stakeholder reply reaches the agent as a user turn or as the answer to its question tool, never through a flag
that switches a method's human checks off. For AI-DLC this means `AIDLC_UNATTENDED` and
`AIDLC_SKIP_HUMAN_PRESENCE_GUARD` stay unset; the dossier lists this as a deviation (the guard proves a reply came,
not who wrote it).

**Leakage audit** (logged on every turn and reported per arm):
- share of brief facts disclosed;
- unsolicited disclosures;
- solution-level content (regex plus a judge);
- rule violations;
- replies the verify pass rejected.

An arm whose leakage differs clearly from the others is flagged in the report.

## 6. Metrics

| Role | Metric | Definition |
|------|--------|------------|
| **Primary** | Partial credit | Fraction of hidden tests passed per run, pooled over all items (open decision 3) |
| Co-primary (reported, not powered) | Resolved; pass@1; pass^3 | All hidden tests pass; probability that 1 run, or all 3 runs, resolve the item |
| Secondary, Phase 2 | Regression rate | Share of earlier-step tests that newly fail at a chain step |
| | Cost per resolved item | Tokens (input, cache write, cache read, output) × the fixed price sheet (§10), every phase counted, divided by resolved items; never the cost the tool itself reports |
| | Wall time; turns | Per item |
| | Interventions | Counts by type (answer, approval, rejection, review, correction), and minutes estimated as 1 min per event + artifact words ÷ 200 per minute. Raw counts are always published (open decision 6) |
| Secondary, added in Phase 3 | Agent test quality | Mutation score of the agent's own tests (never coverage, never used as the grader) |
| | Spec quality | Requirement-traceability coverage; spec smell density (compared between arms only) |
| | Hygiene | Type errors, lint violations per kLOC |
| Exploratory | Judged spec clarity, question relevance | Two judges from model families other than the agent's, pairwise in both orders, arm hidden, κ against 20–30 human labels |
| Audit | Simulator leakage | §5 |

## 7. Repetitions and execution

1. **Runs per cell:** K = 3 from Stage 1 on. Stage 0 runs 2 single episodes.
2. **Blocking:** all arms of one item run back to back in random order, and blocks spread over several days.
   This guards against model drift and cache effects.
3. **Isolation:** a fresh container per run, with hidden tests uploaded after the agent exits. Chain steps
   reuse only the repository state of the same run.
4. **Infrastructure failures** (container, network, API 5xx, **a plan usage limit reached mid-run**) are rerun,
   up to 2 times or in a later batch for usage limits. Their rate is reported. Agent failures (crash, cap hit, gave up) are **not** rerun: they are scored as they stand.
5. **Run record:** each run writes one JSON record to `results/` with:
   - inputs, item, arm, rep and seed;
   - the pinned versions: Claude Code, model, methodology commit, image digest, Harbor;
   - per-phase token splits, cost, time and interventions;
   - test results and leakage counts;
   - paths to the full transcript (JSONL) and the workspace archive.

## 8. Analysis

1. **Primary model:** Bayesian binomial GLMM on hidden-test counts per run:
   `passed | trials(n_tests) ~ arm + (1 | item) + (1 | item:arm)`, with chain steps nested in their chain.
   - Weakly informative priors are fixed in the pre-registration.
   - The result is reported as each arm's posterior difference from the baseline, with a 95% interval.
2. **Contrast family:** "each method vs baseline" on the primary metric, with Holm correction. Arm-vs-arm
   comparisons are exploratory.
3. **Secondary metrics:**
   - log-cost and time in a linear mixed model;
   - paired per-item ratios;
   - intervals from a task-level bootstrap (never run-level).
4. **Robustness check:** model-free paired per-item differences of cell means.
5. **Report:**
   - per-arm means with intervals;
   - the paired differences, their correlations and the achieved minimum detectable effect;
   - a cost–correctness Pareto plot with 2-D intervals ("dominated" only when a paired interval resolves it);
   - a win-rate matrix and an item × arm heatmap;
   - pass@1, pass^3 and stratum breakdowns (exploratory);
   - the leakage audit table;
   - threats grouped by Wohlin's categories.
6. **Noise rule:** any aggregate gap under 3 points is reported as noise, whatever the model says.
7. **Pre-registration:** before Stage 3, a dated commit fixes:
   - hypotheses, the primary metric, the contrast family, the model and priors, α = 0.05;
   - exclusion and stopping rules;
   - the frozen run configuration.

Phase 2 results are **pilot results** and labelled as such: they estimate variance and cost, not rankings.

## 9. Stages and gates

| Stage | Grid | Purpose | Exit criterion |
|-------|------|---------|----------------|
| 0. Smoke | 2 dev tasks × baseline × 1 (2 episodes) | Check containers, hidden-test upload, stakeholder, chain carry-over, cost logging; measure cost per episode and, on the owner's plan, the share of the weekly limit one episode uses | Both episodes finish without infra failure; cost and plan share per episode measured |
| 1. Variance pilot (Phase 2) | 8 items × 3 arms × K=3 (72 episodes) | Estimate between-item variance ω², within-item variance σ² (rerun noise comes from the baseline's 3 repeats, replacing a separate A/A pair), between-arm correlation, cost per episode, leakage; find broken or saturated items | Infra failures under 2%; every item solved by some arm and not saturated in all; leakage comparable across arms |
| 2. Screening (Phase 3, if needed) | Successive halving on new items | Cut arms clearly dominated on both cost and partial credit until the grid fits the budget | Decision recorded in `docs/decisions/` before Stage 3 |
| 3. Confirmatory (Phase 3) | Remaining arms × about 30 fresh items × K=3 | The pre-registered test | — |

**Sizing rule:** before Stage 3, recompute the number of items from the Stage 1 estimates with
n = 7.84·(ω² + 2σ²/K)/δ². With the report's placeholder values, 30 items at K=3 detect gaps of about 22 points
in binary success. Partial credit and cost are the outcomes expected to separate arms. Pilot items are not
reused in Stage 3 if they were inspected or tuned on.

**Sequential stopping (Stage 3):** results are analysed after each block of items. An arm-vs-baseline contrast stops
early when its posterior is decisive or clearly futile, under a rule fixed in the pre-registration (§8). Published
re-analyses suggest this saves 20–40% of the confirmatory grid.

**Tuning budget:** each arm gets the same capped glue-prompt tuning, at most 2 hours, on development tasks only.
The configuration is then frozen.

## 10. Budget

The owner's runs use their Claude Code plan (§3), so the real constraint is the plan's usage limits, not
dollars. Batches are sized to fit one usage window where possible, and every arm of an item runs in the same
batch. The dollar figures below are still computed for every run: they make arms comparable and tell anyone
with an API key what a rerun costs.

The price sheet is fixed for the whole benchmark, from Anthropic's published prices as of 2026-11-03, in US$
per million tokens:

| Model | Input | Output | Cache read | Cache write (assumed 1.25 × input) |
|-------|-------|--------|------------|------------------------------------|
| `claude-opus-5-5` | 4.00 | 20.00 | 0.20 | 5.00 |
| `claude-sonnet-5-5` | 2.00 | 10.00 | 0.10 | 2.50 |
| `claude-haiku-5-5` | 0.10 | 0.50 | — | — |

Planning estimate per episode: about 3 M input tokens (90% cache reads) and 150 k output tokens. That comes to
about **US$5 on Opus 5.5** for the baseline and about **US$7** for a methodology arm, whose extra phases add
about 40%. On Sonnet 5.5, halve these. Stage 0 replaces the estimate with measured cost.

| Stage | Episodes | Opus 5.5 | Sonnet 5.5 |
|-------|----------|----------|------------|
| 0 | 2 | ≈ $10 | ≈ $5 |
| 1 | 72 | ≈ $460 | ≈ $230 |
| Phase 2 total, + 30% for reruns and the simulator | 74 | **≈ $610** | **≈ $300** |
| 3, if screening leaves 6 arms × 30 items × K=3 | 540 | ≈ $3,600 | ≈ $1,800 |
| 3, all 11 arms with no screening | 990 | ≈ $6,750 | ≈ $3,400 |

**On the owner's Claude Code plan** the marginal cost is $0 within the plan's limits (cost study; PR #10). Stage 0
measures the share of the weekly limit one episode uses, and that number decides whether Stage 1 fits in 2–4 weeks
on the current plan, on a higher tier for a month, or on the API at the prices above. Sequential stopping (§9) can
cut the Stage 3 rows by a further 20–40%.

**Spending rules:** every stage needs the owner's explicit go-ahead before it starts (`AGENTS.md`), and the
owner launches its batches. The harness enforces the per-item cap (§3), computed from tokens at the price sheet,
and, on an API key, a per-stage cap equal to the approved budget.

## 11. Open decisions from the evaluation report, settled

| # | Decision | Settled as |
|---|----------|------------|
| 1 | Interface given or produced | Given: external contract fixed in the brief, internals open |
| 2 | How to treat Kiro | Ported to Claude Code (`methodologies/kiro`). The native Kiro IDE is out of scope |
| 3 | Primary metric granularity | Partial test fraction primary; binary resolved co-reported |
| 4 | Simulator strictness | Rubric approver; rubber-stamp run on a subset as a bound |
| 5 | Baseline access to the stakeholder | Allowed, same channel |
| 6 | Intervention cost weights | Assumed weights (1 min/event + 200 words/min) plus raw counts; a human calibration (3–5 people, about 10 items) only if the owner provides the time |
| 7 | Number of arms vs tasks | Phase 2: 3 arms × 8 items; Phase 3: successive halving down to what about 30 items × K=3 can afford |
| 8 | Second agent or model | Not in Phases 2–3; roadmap 4.2 |
| 9 | Languages | Python only |
| 10 | Publication of tasks | Private task repository; about 80% published after the confirmatory run, about 20% kept as a holdout |

## 12. Threats to validity and their mitigations

| Threat | Category | Mitigation here |
|--------|----------|-----------------|
| Templates suited to one agent; Kiro not portable | Internal, external | All arms run in Claude Code from pinned folders; ports and deviations listed in `meta.yaml` |
| Glue prompts tuned for a favoured arm | Internal | Equal capped tuning on dev tasks; frozen config; pre-registration |
| Over-cooperative simulator favours question-heavy arms | Construct | Fact brief, at most 2 facts per answer, verify pass, baseline may ask, leakage audit, sensitivity runs |
| Narrow tests punish valid alternative designs | Construct | Contract-only tests; 2 reference solutions; 2 reviewers |
| Contamination | Construct, external | Tasks written after the cutoff and kept in a private repo; web tools denied; holdout split |
| Model drift | Conclusion | Pinned versions; arms interleaved in blocks over several days |
| Shared state, cache order | Internal | Fresh container per run; hidden tests uploaded after; cost reported with and without cache discounts |
| Infrastructure noise | Internal | Fixed resources; infra failures rerun and reported; rerun noise estimated from the baseline's repeats |
| Heavy methods hit caps by design | Internal, construct | Questions and approvals are not capped, only corrective interventions; time and cost caps identical for all arms; cap-hit rate reported per arm |
| Agent's own tests as grader | Construct | Never; reported only through mutation score |
| Low power, many metrics | Conclusion | One primary metric and contrast family; Holm correction; achieved MDE reported; Phase 2 labelled pilot |
| Generalising beyond one agent | External | Results stated as conditional on the pinned agent and model |

## 13. What this means for Phase 2

| Roadmap row | Takes from this protocol |
|-------------|-------------------------|
| 2.0 (owner) | Docker Desktop; a subscription token from `claude setup-token` (no API key needed for the owner's runs); optionally a second provider's key for the simulator sensitivity run |
| 2.1 | Schemas for run records (§7) and tasks (§4.1) |
| 2.2 | Fixed conditions (§3), caps, network allowlist, denied web tools, gate mapping (§5); both driver backends (`plan`: `claude -p` with streamed JSON; `api`: Agent SDK); token redaction; the spike also checks, on both backends, that stakeholder answers count as human turns for AI-DLC |
| 2.4 | 2 development tasks + 6 pilot tasks (8 items) to §4 rules, in the private task repository |
| 2.5 | Stakeholder rules, verify pass and leakage logging (§5) |
| 2.6 | Metrics (§6) and analysis (§8). The analysis libraries (PyMC/Bambi or equivalent) are added to `tech-stack.md` in that change |
| 2.7 | Stage 0 (2 episodes) then Stage 1 (§9), each after the owner approves its budget |

Roadmap 1.6 picks the two methods and updates rows 2.3 and 2.4 to match these numbers.
