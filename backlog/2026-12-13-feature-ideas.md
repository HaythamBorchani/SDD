# Feature ideas: getting evidence without the full benchmark harness

**Context:** the owner asked for feature ideas because the planned evaluation harness may be too costly and
unrealistic to build and run. The harness means Harbor in Docker, a simulated stakeholder and about 92 scored
runs for the Phase 2 pilot (protocol, PR #9).

The project goal (README) is to find the best way to use coding assistants while keeping engineering and
structured methods, and avoiding vibe-coding risks. The question is which features serve that goal at a cost
and effort a single owner can sustain.

This note is input, not a plan. Nothing here is on the roadmap. Ideas 1–5 and 11–14 would change the scope in
`specs/mission.md`, which needs the owner's approval.

**Already built** (reused by most ideas): 10 methodology templates installable with one command, a dossier and
prompt sheet per method, two literature reviews, the evaluation protocol (PR #9), the cost study (PR #12) and
the GitHub Pages hub.

## Options

Each idea is rated on four scales, from ● (low) to ●●● (high).

| Scale | What it rates |
|-------|---------------|
| Cost | Model spend |
| Effort | Work to build |
| Evidence | How strongly its results can rank methods |
| Value today | Use to the owner before any result exists |

### A. Cheaper ways to get evidence

#### 1. Measure real work from Claude Code transcripts (Recommended)

What it is:
- Claude Code saves every session as a JSONL file under `~/.claude/projects/`. Each assistant message records
  its token usage: input, cache write, cache read, output and thinking tokens. This was checked on this machine.
- A `sddbench log` command would join those transcripts with git history into one record per feature.

What each record holds:
- the method used;
- tokens, turns and wall time;
- the owner's interventions (messages typed);
- test results;
- whether the work was later reverted or heavily rewritten.

How it is used:
- The owner alternates methods across real features in real projects, by a pre-set schedule (A-B-A-B) rather
  than by choice, so the method isn't picked to suit the feature.
- The comparison is "for features of a similar size, which method needed fewer tokens and interventions and
  was reverted less".

| Cost | Effort | Evidence | Value today |
|------|--------|----------|-------------|
| ● $0 extra; the work happens anyway | ●● about a week | ●● realistic but confounded | ●●● a cost dashboard of the owner's own AI use |

Risks:
- Features differ, so many are needed (roughly 10+ per method) before differences are believable.
- Size must be normalised, for example by lines changed or by number of requirements.
- The owner knows which method is in use, so the study can't be blind.
- Transcripts may contain private code or secrets. Records must stay local, and only aggregates may be
  published.

#### 2. A small benchmark without Harbor or Docker (Recommended)

What it is: 3–5 small tasks. Each run gets a fresh git worktree, and Claude Code runs headless on the owner's
plan. Hidden tests are copied in and run only after the agent finishes.

What it keeps from the protocol:
- the same task for every method;
- hidden tests;
- repeats.

What it drops:
- container isolation;
- the simulated stakeholder (tasks with no planted ambiguity, or answers fixed in a file).

| Cost | Effort | Evidence | Value today |
|------|--------|----------|-------------|
| ● plan only (≈ $2–3 per run on DeepSeek, if wanted) | ●● a few days | ●●● controlled, but small | ● |

Risks:
- Without containers, a run could read files outside its worktree. Deny those paths through Claude Code's
  permission settings, and check the transcripts afterwards.
- With few tasks, conclusions are tentative.

#### 3. Score the specs, not the code (Recommended)

What it is: each method's spec gets two kinds of check.
- **Deterministic checks:**
  - every requirement has an acceptance criterion;
  - criteria are testable (EARS-style "when … the system shall …");
  - no open `[NEEDS CLARIFICATION]` markers;
  - size;
  - links from requirements to tests.
- **A rubric scored by a model:** clarity, goals and non-goals, ambiguity left unresolved. It is calibrated on
  a few specs the owner grades by hand.

Inputs: specs from idea 1 or 2, or specs that each method writes for the same brief. Writing a spec is a
fraction of a full run's tokens.

| Cost | Effort | Evidence | Value today |
|------|--------|----------|-------------|
| ● cents per spec | ●● | ●● on spec quality, not on working software | ●● turns into idea 11 |

#### 4. Study public repositories

What it is:
- Find public GitHub repos that use these methods, through their marker folders: `.specify/` (Spec Kit),
  `openspec/`, `.kiro/specs/`, `_bmad/`, `PRPs/`.
- Compare their histories: how often commits are reverted, test-to-code ratio, CI failure rate, how often
  specs are updated after the code, and project survival.

| Cost | Effort | Evidence | Value today |
|------|--------|----------|-------------|
| ● API calls only | ●● | ● observational: it shows correlation, not cause | ●● shows how each method is actually used |

Risks:
- Selection bias: teams that adopt a method differ from teams that don't.
- GitHub's API limits searches.
- Results must be reported per repo, with no claims about individual developers.

#### 5. Combine published studies

Collect every published result on SDD and on agent planning (Fan et al., the Uvik benchmark, vendor reports)
into one evidence table. Grade each result on whether it was independent, how many runs it had, and how its
tasks compare to ours.

| Cost | Effort | Evidence | Value today |
|------|--------|----------|-------------|
| ● | ● the reports already hold most of it | ● second-hand | ●● |

### B. The methodology library as a product

#### 6. Method picker

A short questionnaire recommends a method and explains why, using the dossiers. It asks about:
- project size;
- greenfield or brownfield;
- solo or team;
- tolerance for process;
- agent used.

A static HTML page on the hub. ● cost · ● effort · value today ●●●.

#### 7. Comparison matrix

One page comparing all methods on the same fields:
- artifacts;
- approval steps;
- setup effort;
- supported agents;
- token overhead (to be measured);
- licence;
- upstream activity.

Mostly generated from the methods' `meta.yaml` files. ● · ● · ●●●.

#### 8. Better installation

`instantiate.py` gains four abilities:
- `--uninstall`;
- `--switch` (from one method to another, keeping the user's own files);
- `--upgrade` (to a new pinned version);
- more agents: Cursor, Codex CLI, GitHub Copilot.

● · ●● · ●●.

#### 9. Upstream tracker (roadmap 3.4, brought forward)

A weekly check compares each method's pinned version with its latest release and lists what changed. It can
run as a scheduled GitHub Action that opens an issue. ● · ● · ●●.

#### 10. Our own lightweight method (Phase 4, brought forward)

Design a minimal method now from the literature: short spec, acceptance tests first, one approval step. Then
compare it with the others on the owner's real work (idea 1). ● · ●● · ●●.

### C. Guardrails against vibe coding

#### 11. Spec checker

The deterministic checks of idea 3 as a command for any project. It reads any method's spec format and flags:
- requirements that can't be tested;
- missing non-goals;
- unresolved questions;
- requirements with no test.

● · ●● · ●●●.

#### 12. Spec-to-test traceability in CI

A GitHub Action that fails a pull request in either case:
- a requirement has no test;
- code under a spec's area changed but the spec didn't.

It catches the main vibe-coding risk: code drifting away from what was agreed. ● · ●● · ●●●.

#### 13. Vibe-risk score for any repository

A report on any repository, run locally or as a GitHub Action:
- whether specs exist and are kept current;
- the share of AI-assisted commits that came with tests;
- commit size;
- revert rate;
- untested files.

It shares its mining code with idea 4. ● · ●● · ●●.

#### 14. Claude Code hooks that enforce a method

Turn a method's advice into rules the agent can't skip, using Claude Code hooks. For example:
- block code edits until the spec is approved;
- block a commit while tests fail;
- require a test file before its implementation file.

Ship one set of hooks per method, next to its template. ● · ●● · ●●●. Hooks are also a lever to measure:
idea 1 could compare a method with and without them.

## Recommendation

Use **ideas 1, 3 and 2** as the evidence engine, in that order:
1. Measure real work at no extra cost.
2. Score specs cheaply and reproducibly.
3. Keep a small controlled benchmark to check what the real-work data suggests.

Keep the Harbor harness and the full protocol as an optional later phase, for when the cheap evidence finds a
difference worth confirming, or when credits or a budget appear.

Add **ideas 14 and 9** as quick wins: they pay off on day one whatever the evidence says. Ideas 11–12 follow
naturally from idea 3.

If accepted, this would:
- **Change `specs/mission.md`:**
  - add real-work measurement and spec scoring to "In scope";
  - change "Success looks like" from "4 methods × 3 tasks × 3 repetitions" to "a recommendation backed by real
    work, spec scores and a small controlled benchmark".
- **Rewrite Phases 2–3 of the roadmap:**
  - Phase 2 would become: transcript logger → spec checker → small benchmark → first comparison.
  - The protocol (PR #9) would still apply to the small benchmark, with containers and the simulated
    stakeholder made optional.
- **Retire roadmap 2.0**: Docker would no longer be needed to start.
