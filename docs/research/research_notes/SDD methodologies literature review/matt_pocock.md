# Matt Pocock (AI Hero / Total TypeScript): planning-first workflow for AI coding agents

Research date: 2026-12-10. Main primary source: the `mattpocock/skills` repository, cloned at commit `de544d8` (2026-12-10, package version 1.3.2), and its full git history back to the initial commit (2026-02-03). Abbreviation used below: `GH` = `https://github.com/mattpocock/skills/blob/main`. Quoted skill text was read directly from the repo files. Where a claim rests on a search snippet or a page summary rather than a file I read in full, the bullet says so.

## 1. What is the end-to-end workflow?

### Takeaway
The brief's description is right for **early 2026** (grill-me → write-a-prd → prd-to-plan / prd-to-issues → Ralph loop with progress.txt). By late 2026 the method has been renamed and reorganised:

`/setup-matt-pocock-skills` (once per repo) → `/grill-with-docs` (grilling plus glossary/ADR upkeep) → optional `/prototype` detour → `/to-spec` (spec, formerly "PRD") → `/to-tickets` (tracer-bullet tickets with blocking edges) → `/implement` per ticket with `/clear` between tickets, **or** `/implement-spec` (a parallel subagent orchestrator) → each build runs `/tdd` then `/code-review` → `/pr` → `/retro`.

Ralph-style AFK loops still exist. They have moved out of the skills into a separate deterministic orchestrator (Sandcastle, or a shell script or CI job).

### Cited Findings

**Latest state (v1.3.2, Oct–Dec 2026): the "main flow" as defined by his `ask-matt` router skill**
- The `ask-matt` skill defines one "main flow: idea → ship", three "on-ramps" (`/triage`, `/diagnosing-bugs`, `/wayfinder`) that merge onto it, a codebase-health loop, and standalone skills — [GH/skills/engineering/ask-matt/SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/ask-matt/SKILL.md)
- Main-flow step 1: "`/grill-with-docs` sharpens the idea by interview. Start here whenever you are working in a working directory: it's stateful, retaining what it learns in `GLOSSARY.md` and ADRs." With no working directory, use `/grill-me` — [ask-matt SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/ask-matt/SKILL.md)
- Step 2, a branch: if a question needs a runnable answer (state, business logic, a UI), detour through `/handoff` → `/prototype` in a fresh session → `/handoff` back — [ask-matt SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/ask-matt/SKILL.md)
- Step 3, a branch on "is this a multi-session build?":
  - **Yes** → `/to-spec`, then `/to-tickets`. Then either `/implement` per ticket, "`/clear`ing context between each one", or `/implement-spec` for the whole spec in one run.
  - **No** → `/implement` in the same context window.
  - Either way, the code is built "by driving `/tdd` (one red-green slice at a time) and closes out with `/code-review`".
  - Source: [ask-matt SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/ask-matt/SKILL.md)
- `/pr` shapes the pull request body: "the smallest visual that shows the change, before/after evidence that it works, and a one-way or two-way door call" — [ask-matt SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/ask-matt/SKILL.md)
- Step 4: "`/retro` closes the loop." It suggests changes to the agent's environment, not the code: "Mechanical mistakes become deterministic checks; judgement calls become coding standards" — [ask-matt SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/ask-matt/SKILL.md)
- Precondition: run `/setup-matt-pocock-skills` once per repo before the first engineering flow. It configures the issue tracker, triage labels and domain-doc layout — [ask-matt SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/ask-matt/SKILL.md); [README](https://github.com/mattpocock/skills/blob/main/README.md)
- The spec step is optional for single-session work. His FAQ answers "Why not go straight from grilling to `/to-tickets` and skip the spec?" with: "Often you should. The spec is worth its step only on multi-session work… On a single-session change… Go from grilling to `/implement`" — [GH/docs/engineering/to-spec.md](https://github.com/mattpocock/skills/blob/main/docs/engineering/to-spec.md)
- On-ramp for huge or foggy efforts: `/wayfinder` charts "a shared map of decision tickets on the issue tracker and resolves them one at a time, producing decisions, not deliverables". When the map clears, it "hands off, it doesn't build: merge onto the main flow at `/to-spec`" — [ask-matt SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/ask-matt/SKILL.md)
- Incoming bugs and requests go through `/triage`, which produces agent-ready issues. Tickets produced by `/to-tickets` are "already agent-ready, so don't triage them" — [ask-matt SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/ask-matt/SKILL.md)

**Earlier state (Feb–Apr 2026): the version the brief describes**
- The initial repo (2026-02-03) already contained `write-a-prd`. Its process:
  1. Ask for a long description of the problem.
  2. Explore the repo.
  3. Present alternative options.
  4. "Interview the user about the implementation. Be extremely detailed and thorough."
  5. Hammer out the scope.
  6. Sketch the modules, looking for deep modules.
  7. Write the PRD and submit it "as a GitHub issue".

  Source: git history of [mattpocock/skills](https://github.com/mattpocock/skills/commits/main), commit `985d8fc`, file `write-a-prd/SKILL.md`.
- `prd-to-issues` was added 2026-02-20 (commit `8e51ff7`). It broke a PRD GitHub issue into "independently-grabbable GitHub issues using vertical slices (tracer bullets)" with `gh issue create`, in dependency order — [repo history](https://github.com/mattpocock/skills/commits/main)
- `grill-me` was added 2026-02-25 (commit `78649ba`). Its entire original text: "Interview me relentlessly about every aspect of this plan until we reach a shared understanding. Walk down each branch of the design tree, resolving dependencies between decisions one-by-one." — [repo history](https://github.com/mattpocock/skills/commits/main)
- `prd-to-plan` was added 2026-03-02 (commit `4dd409d`): "Turn a PRD into a multi-phase implementation plan using tracer-bullet vertical slices, saved as a local Markdown file in ./plans/". It was removed 2026-04-17 (commit `a77fa6e`). On the same day `write-a-prd` was renamed `to-prd` and `prd-to-issues` became `to-issues` (commits `aaf3050`, `8868f54`) — [repo history](https://github.com/mattpocock/skills/commits/main)
- On 2026-07-02 (commit `386d4ff`, released as v1.1.0 on 2026-07-08) the planning skills were unified. The commit message reads:
  - "Rename /to-prd → /to-spec. 'spec' is now the single through-line term."
  - "Merge /to-plan + /to-issues into one /to-tickets skill… one medium-agnostic artifact that reads as a sequential plan (local…, edges as text) or a parallelizable DAG (real tracker, native blocking links)."
  - "ask-matt now routes idea → /to-spec → /to-tickets → /implement."

  Source: [commit 386d4ff](https://github.com/mattpocock/skills/commit/386d4ff)
- His FAQ on the rename: "Where did `/to-prd` go? It is this skill, renamed in v1.1… The old vocabulary is replaced by the pair *spec* and *tickets*. The spec is the destination and the decisions that fix it. The tickets are the steps that get there. If you change direction, delete the unfinished tickets and keep the spec." — [GH/docs/engineering/to-spec.md](https://github.com/mattpocock/skills/blob/main/docs/engineering/to-spec.md)

**The Ralph loop stage (Jan 2026 articles)**
- His "Getting Started With Ralph" guide (page `updatedAt` 2026-01-08) runs as follows:
  1. Use Claude Code plan mode (shift-tab) to draft a plan and save it as `PRD.md`.
  2. Create an empty `progress.txt`.
  3. Run `ralph-once.sh` by hand (human in the loop), checking each commit.
  4. Then run `afk-ralph.sh <N>` with an iteration cap, inside `docker sandbox run claude`.

  Source: [aihero.dev/getting-started-with-ralph](https://www.aihero.dev/getting-started-with-ralph) (read through a summarising fetch; scripts not reproduced in full)
- "11 Tips For AI Coding With Ralph Wiggum" (page `updatedAt` 2026-01-08) says "Ralph Is A Loop" and places Ralph after vibe coding, planning and multi-phase plans — [aihero.dev/tips-for-ai-coding-with-ralph-wiggum](https://www.aihero.dev/tips-for-ai-coding-with-ralph-wiggum) (summarising fetch)

**Correction to the brief.** In the early version, "PRD → multi-phase plan" (`prd-to-plan`, a local `./plans/*.md` file) and "PRD → GitHub issues" (`prd-to-issues`) were **alternative** paths, not two steps in a row. In the latest version both are merged into `/to-tickets`. In the Jan 2026 Ralph guide, the "PRD" fed to Ralph was a plan-mode output or a `prd.json` task list, not necessarily the structured PRD issue.

### Inferences
- The method is best described as a pipeline of separate stages, each a small skill and each closing with a human approval. The stages are alignment (grill), synthesis (spec), decomposition (tickets as a dependency graph), execution (TDD per ticket in a fresh context) and review (two-axis review, then retro). The method has absorbed Ralph's execution ideas (one task per fresh context, progress kept outside the model) into `/implement` + `/clear` and `/implement-spec`. Fully unattended looping is left to separate tooling (Sandcastle).

### Gaps
- No video transcripts or paid course material (AI Hero "Claude Code for Real Engineers" cohorts) were consulted. The method is reconstructed from the public repo and public aihero.dev pages.
- The exact original publish dates of the Ralph articles are not shown on the pages. Only `updatedAt` 2026-01-08 is visible.

## 2. What artifacts and templates does each stage produce, and what are the skills?

### Takeaway
The artifacts are:
- per-repo config docs (`docs/agents/*.md`, plus an `## Agent skills` block in CLAUDE.md or AGENTS.md)
- durable domain docs (`GLOSSARY.md`, `docs/adr/`)
- a disposable spec (PRD-style template, published to the tracker)
- tracer-bullet tickets (one file per ticket under `.scratch/<feature>/issues/`, or tracker issues with native blocking links)
- commits and a PR
- in the Ralph variant, `PRD.md` or `prd.json` plus a session-scoped `progress.txt`

### Cited Findings

**Repo and packaging**
- `mattpocock/skills` describes itself as "Skills for Real Engineers. Straight from my .agents directory." It was created 2026-02-03. Package `mattpocock-skills` is at v1.3.2. Releases:

  | Version | Date |
  |---|---|
  | 1.0.0 | 2026-06-17 |
  | 1.1.0 | 2026-07-08 |
  | 1.2.0 | 2026-08-05 |
  | 1.3.0 | 2026-09-29 |
  | 1.3.2 | 2026-10-29 |

  Source: [GitHub API repo metadata](https://github.com/mattpocock/skills); [GH/CHANGELOG.md](https://github.com/mattpocock/skills/blob/main/CHANGELOG.md); `package.json` history.
- Install as a Claude Code plugin with `claude plugin install mattpocock-skills@claude-plugins-official`, or with `npx skills@latest add mattpocock/skills`. Then "Run `/setup-matt-pocock-skills`" once per repo — [README](https://github.com/mattpocock/skills/blob/main/README.md)
- Skills are split into **user-invoked** skills ("their job is to orchestrate") and **model-invoked** skills ("hold the reusable discipline"). "A user-invoked skill may invoke model-invoked skills, but never another user-invoked one." — [README](https://github.com/mattpocock/skills/blob/main/README.md)

**Stage 0: setup (`setup-matt-pocock-skills`, user-invoked)**
- Asks three things in order:
  - A: the issue tracker (GitHub, GitLab, local markdown, or other).
  - B: the triage labels. Defaults are `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`.
  - C: the domain docs layout. Default is single-context: one `GLOSSARY.md` plus `docs/adr/`.
- Writes `docs/agents/issue-tracker.md`, `docs/agents/domain.md`, `docs/agents/triage-labels.md` and an `## Agent skills` block in CLAUDE.md or AGENTS.md.
- "Explore, present what you found, confirm with the user, then write."

Source: [GH/skills/engineering/setup-matt-pocock-skills/SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/setup-matt-pocock-skills/SKILL.md)
- Local-markdown tracker conventions:
  - "One feature per directory: `.scratch/<feature-slug>/`"
  - "The spec is `.scratch/<feature-slug>/spec.md`"
  - "Implementation issues are one file per ticket at `.scratch/<feature-slug>/issues/<NN>-<slug>.md`… never a single combined tickets file"
  - Triage state is kept as a `Status:` line.
  - Comments are appended under `## Comments`.

  Source: [GH/skills/engineering/setup-matt-pocock-skills/issue-tracker-local.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/setup-matt-pocock-skills/issue-tracker-local.md)

**Stage 1: grilling (`grill-with-docs` = `grilling` + `domain-modeling`; `grill-me` without docs)**
- `grill-with-docs` is literally: "Call the Skill tool twice, for 'grilling' and 'domain-modeling'." — [GH/skills/engineering/grill-with-docs/SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/grill-with-docs/SKILL.md)
- The `grilling` primitive (current version):
  - Map the work as a "design tree" and work it in "rounds".
  - The "frontier" is every decision whose prerequisites are settled. "Ask the whole frontier in one round: number each question and give your recommended answer."
  - Format: `❓ **Q1** - **<title>**: <body>` then `➡️ <recommended answer>`.
  - "Word each question so 'yes' accepts your recommended answer."
  - "Finding _facts_ is your job, never the user's… dispatch a sub-agent with a fresh context window… The _decisions_ are the user's."
  - "The session is done when the frontier is empty… Do not act on it until the user confirms you have reached a shared understanding."

  Source: [GH/skills/productivity/grilling/SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md)
- The round-based frontier interview arrived on 2026-07-16 (commit `a4b2009`, "feat(grilling): round-by-round frontier interview"). It replaced the earlier rule to "ask questions one at a time" (added 2026-03-26, commit `a6bdfd9`) — [repo history](https://github.com/mattpocock/skills/commits/main)
- What `domain-modeling` produces: `GLOSSARY.md` (the shared "ubiquitous language", formerly `CONTEXT.md`) and ADRs, updated inline — [README](https://github.com/mattpocock/skills/blob/main/README.md); [GH/GLOSSARY.md](https://github.com/mattpocock/skills/blob/main/GLOSSARY.md). Matt calls it possibly "the single coolest technique in this repo" — [README](https://github.com/mattpocock/skills/blob/main/README.md)

**Stage 2: spec (`to-spec`, formerly `write-a-prd` / `to-prd`)**
- "Do NOT interview the user; just synthesize what you already know."
- Steps:
  1. Explore the repo, using the glossary vocabulary and respecting ADRs.
  2. Sketch the test seams: "Use the highest seam possible… the ideal number is one". Check them with the user.
  3. Write the spec and publish it to the tracker with the `ready-for-agent` label.

  Source: [GH/skills/engineering/to-spec/SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-spec/SKILL.md)
- Spec template headings, unchanged since the original PRD template apart from the word PRD→spec and a prototype-snippet exception:
  - `## Problem Statement` (user's perspective)
  - `## Solution` (user's perspective)
  - `## User Stories`: "A LONG, numbered list", each "As an <actor>, I want a <feature>, so that <benefit>"
  - `## Implementation Decisions`: modules, interfaces, architecture, schema, API contracts; "Do NOT include specific file paths or code snippets"
  - `## Testing Decisions`: what makes a good test, which modules, prior art
  - `## Out of Scope`
  - `## Further Notes`

  Source: [to-spec SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-spec/SKILL.md); original in commit `985d8fc` `write-a-prd/SKILL.md`
- The spec is not a living document: "Nothing keeps it in sync… it is a snapshot… Treat it as disposable after the work ships. Your `GLOSSARY.md` and ADRs are the files meant to last." — [GH/docs/engineering/to-spec.md](https://github.com/mattpocock/skills/blob/main/docs/engineering/to-spec.md)

**Stage 3: tickets (`to-tickets`, formerly `prd-to-issues` / `to-issues` + `prd-to-plan` / `to-plan`)**
- Process:
  1. Gather context.
  2. Explore the codebase (optional; look for prefactoring, "Make the change easy, then make the easy change").
  3. Draft vertical slices.
  4. Quiz the user.
  5. Publish.

  Source: [GH/skills/engineering/to-tickets/SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-tickets/SKILL.md)
- Vertical-slice rules:
  - "Each slice cuts a narrow but COMPLETE path through every layer (schema, API, UI, tests)"
  - "demoable or verifiable on its own"
  - "sized to fit in a single fresh context window"
  - "Any prefactoring should be done first"
  - Each ticket declares its "blocking edges"
  - Wide refactors are the exception: they are sequenced as expand → migrate batches → contract

  Source: [to-tickets SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-tickets/SKILL.md)
- Quiz: present Title, Blocked by and What it delivers, then ask about granularity, blocking edges, and merge or split. "Iterate until the user approves the breakdown." — [to-tickets SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-tickets/SKILL.md)
- Local ticket template:

  ```
  # <NN>: <Ticket title>
  **What to build:** …
  **Blocked by:** … or "None (can start immediately)"
  **Status:** ready-for-agent
  - [ ] Acceptance criterion…
  ```

  The tracker version has `## Parent (optional)`, `## What to build`, `## Acceptance criteria`, and `## Blocked by` (omitted when native edges are used). Tickets are published blockers-first. "Work the frontier: any ticket whose blockers are all done." "Do NOT close or modify any parent issue." — [to-tickets SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-tickets/SKILL.md)
- Historical plan template (`prd-to-plan`, Mar–Apr 2026): `# Plan: <Feature>`, `> Source PRD`, `## Architectural decisions` (routes, schema, key models), then `## Phase N: <Title>` with `**User stories**`, `### What to build` and `### Acceptance criteria` checkboxes, written to `./plans/<feature>.md` — commit `4dd409d` `prd-to-plan/SKILL.md` in [repo history](https://github.com/mattpocock/skills/commits/main)
- Historical issue template (`prd-to-issues`, Feb 2026): `## Parent PRD #N`, `## What to build`, `## Acceptance criteria`, `## Blocked by`, `## User stories addressed`. The first slice was to be "the simplest possible end-to-end path (the 'hello world' tracer bullet)". It ended by printing a summary table — commit `8e51ff7` in [repo history](https://github.com/mattpocock/skills/commits/main)

**Stage 4: implement (`implement`, `implement-spec`, `tdd`, `code-review`, `pr`)**
- `implement` (added 2026-06-10) in full:
  - Fetch the ticket and its spec, and state the ticket title.
  - "Call the Skill tool with 'tdd' where possible, at pre-agreed seams."
  - "Run typechecking regularly, single test files regularly, and the full test suite once at the end."
  - "commit your work to the current branch."
  - "Then call the Skill tool with 'code-review'… Commit any fixes on top."

  Source: [GH/skills/engineering/implement/SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/implement/SKILL.md)
- `implement-spec` (added in-progress 2026-08-21, graduated in v1.3.0 2026-09-29):
  - Treats tickets as a "task graph" with a "frontier".
  - "Delegate all hands-on work… to subagents, each started with a fresh context window."
  - Each implementer subagent works in its own worktree and branch, calls `tdd`, and merges in the integration-branch tip. A "merger subagent" merges it into the integration branch.
  - It then runs `code-review` on the integration branch, and fixes are made "in a single fresh implementer subagent".

  Source: [GH/skills/engineering/implement-spec/SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/implement-spec/SKILL.md); [CHANGELOG 1.3.0](https://github.com/mattpocock/skills/blob/main/CHANGELOG.md)
- `tdd`:
  - "Test only at pre-agreed seams. Before writing any test, write down the seams under test and confirm them with the user."
  - Anti-patterns: implementation-coupled, tautological, and "Horizontal slicing: writing all tests first, then all implementation". Work instead in "vertical slices… one test → one implementation → repeat, each test a tracer bullet".
  - "Red before green"; "Refactoring is not part of the loop. It belongs to the review stage."

  Source: [GH/skills/engineering/tdd/SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/tdd/SKILL.md)
- `code-review`:
  - Reviews the diff since a fixed point on two axes, run as parallel fresh sub-agents.
  - **Standards**: the repo's documented standards plus a Fowler smell baseline.
  - **Spec**: "requirements… missing or partial; behaviour… that wasn't asked for (scope creep); … implementation looks wrong", each finding quoting the spec line, under 400 words.
  - Reports are not merged or reranked.

  Source: [GH/skills/engineering/code-review/SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md)

**Ralph-variant artifacts (Jan 2026)**
- `PRD.md` plus `progress.txt`. `ralph-once.sh` runs `claude --permission-mode acceptEdits` with a prompt referencing `@PRD.md @progress.txt`: "Find the next incomplete task and implement it… Commit… Update progress.txt… ONLY DO ONE TASK AT A TIME." — [aihero.dev/getting-started-with-ralph](https://www.aihero.dev/getting-started-with-ralph) (summarising fetch)
- `afk-ralph.sh <iterations>`:
  - Uses `set -e`.
  - Each iteration runs `docker sandbox run claude --permission-mode acceptEdits -p "<prompt>"`. The prompt says to choose the highest-priority task, run tests and type checks, update the PRD, append to `progress.txt`, commit, and "ONLY WORK ON A SINGLE TASK".
  - It exits when the output contains `<promise>COMPLETE</promise>` ("PRD complete after $i iterations.").

  Source: [aihero.dev/getting-started-with-ralph](https://www.aihero.dev/getting-started-with-ralph) (summarising fetch)
- Task-list format in the tips article: a `prd.json` whose items have `category`, `description`, `steps` and `passes: false` (set to true when done). He says GitHub Issues, Linear or Beads work equally well as task sources — [aihero.dev/tips-for-ai-coding-with-ralph-wiggum](https://www.aihero.dev/tips-for-ai-coding-with-ralph-wiggum) (summarising fetch)
- `progress.txt`: "Every Ralph loop I run emits a progress.txt file, committed directly to the repo." The idea came from Anthropic's article on long-running agent harnesses. "Don't keep progress.txt forever… It's session-specific, not permanent documentation." — [aihero.dev/tips-for-ai-coding-with-ralph-wiggum](https://www.aihero.dev/tips-for-ai-coding-with-ralph-wiggum) (search-snippet quotes)

### Inferences
- The current repo has no `progress.txt` equivalent. Progress state lives in the issue tracker (ticket `Status:` lines or closed issues), in git commits, and in the integration branch. This is consistent with the factory principle that "a run's only memory of earlier runs is the ticket tracker, the git host and the orchestrator" ([GH/skills/in-progress/software-factory/SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/SKILL.md)).

### Gaps
- I did not read in full the `domain-modeling` ADR-FORMAT.md / GLOSSARY-FORMAT.md, `triage/AGENT-BRIEF.md` or `wayfinder` SKILL.md. Their exact templates are not reproduced here.
- The verbatim full text of `ralph-once.sh` / `afk-ralph.sh` was not captured. The fetch tool limits quoting, so the description above is reconstructed from fragments.

## 3. What principles does he emphasise?

### Takeaway
His framing is "real engineering, not vibe coding". Classic software-engineering fundamentals (Pragmatic Programmer, DDD, XP, Ousterhout's deep modules, Fowler) are applied to agents. The principles are:
- alignment through grilling
- a shared language
- small vertical tracer-bullet slices
- fast feedback loops (types, tests, browser)
- deep modules and testing at seams
- strict context-window hygiene (the "smart zone")
- the human owns the decisions while the agent finds the facts

### Cited Findings
- The README names four failure modes and their fixes:
  - #1 "The Agent Didn't Do What I Want" → "a grilling session"
  - #2 "The Agent Is Way Too Verbose" → a shared language (`GLOSSARY.md`)
  - #3 "The Code Doesn't Work" → "feedback loops: static types, browser access, and automated tests", with red-green-refactor
  - #4 "We Built A Ball Of Mud" → "caring about the design of the code", deep modules, `/improve-codebase-architecture` "once every few days"

  Source: [README](https://github.com/mattpocock/skills/blob/main/README.md)
- Quotes he uses as epigraphs: "No-one knows exactly what they want" and "Always take small, deliberate steps. The rate of feedback is your speed limit. Never take on a task that's too big." (The Pragmatic Programmer); "Invest in the design of the system every day" (Kent Beck) — [README](https://github.com/mattpocock/skills/blob/main/README.md)
- Don't outsource the decisions: "Finding facts is your job, never the user's… The decisions are the user's: put each to them and wait." — [grilling SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md)
- Context hygiene: "Keep steps 1–3 in one unbroken context window (don't compact or clear until after `/to-tickets`)… Each `/implement` then starts fresh." The limit is the "smart zone… (~150k tokens on state-of-the-art models)" — [ask-matt SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/ask-matt/SKILL.md)
- Phase-boundary decision tree, in order: Continue → `/clear` → `/handoff` → Subagent (if AFK-able) → `/compact` (default last). "Compacting mid-phase makes the agent lose the thread." He frames each option as primary source versus secondary source — [GH/skills/engineering/ask-matt/PHASE-BOUNDARIES.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/ask-matt/PHASE-BOUNDARIES.md)
- Ralph-era principles (the 11 tips):
  - start HITL, then go AFK
  - capped iterations (5–10 for small tasks, 30–50 for large ones; no infinite loops)
  - define the end state, not the steps
  - track progress
  - feedback loops (types, tests, Playwright MCP, lint, pre-commit hooks blocking commits)
  - small steps against context rot
  - "Prioritize Risky Tasks" (spikes, architecture, integration first, done HITL)
  - explicitly define software quality (prototype, production or library)
  - Docker sandboxes
  - "Make It Your Own"

  Source: [aihero.dev/tips-for-ai-coding-with-ralph-wiggum](https://www.aihero.dev/tips-for-ai-coding-with-ralph-wiggum) (summarising fetch)
- The "Start slow" brakes on automation: "Every trigger is an accelerator. Accelerators without brakes make a slop cannon." The three brakes are automated checks, automated review and human review. "cap every loop of runs at a few tries before a human" — [software-factory SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/SKILL.md)
- Anti-waterfall: "The goal is to ship small increments, not to plan something very big… Wayfinder is 'prototypemaxxing', not 'planmaxxing'." — [GH/docs/engineering/wayfinder.md](https://github.com/mattpocock/skills/blob/main/docs/engineering/wayfinder.md)

### Inferences
- "Types as guardrails" appears as one feedback loop among several ("static types"; `implement` says "Run typechecking regularly"). It is not a separate principle in the current skills.

### Gaps
- No primary-source statement found that uses the exact phrase "don't outsource the thinking". The nearest equivalent is the grilling rule on facts versus decisions.

## 4. Where are the human checkpoints, and which steps run unattended?

### Takeaway
Everything up to and including ticket approval is human-in-the-loop by design. Execution can be HITL (`/implement` per ticket, watched) or agent-orchestrated in one session (`/implement-spec`). Truly AFK execution is assigned to deterministic external loops: Ralph scripts, Sandcastle or CI. Merging stays with the human.

### Cited Findings
Human gates in the current flow:
1. **Setup.** Each section is confirmed, and the draft is shown before writing — [setup SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/setup-matt-pocock-skills/SKILL.md)
2. **Grilling.** Every round waits for the user's answers. The agent does "not act on it until the user confirms… shared understanding" — [grilling SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md)
3. **Spec.** The test seams are checked with the user ("Check with the user that these seams match their expectations"). There is no other interview — [to-spec SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-spec/SKILL.md). His advice on what to review: "Read the seams and the out-of-scope section" — [docs/engineering/to-spec.md](https://github.com/mattpocock/skills/blob/main/docs/engineering/to-spec.md)
4. **Tickets.** "Iterate until the user approves the breakdown." — [to-tickets SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-tickets/SKILL.md)
5. **TDD seams.** These are confirmed with the user before any test is written — [tdd SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/tdd/SKILL.md)
6. **PR and merge.** Human review is the third brake, "a human reads the PR before it merges" — [software-factory SKILL.md](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/SKILL.md)

Unattended (AFK) parts:
- The `ready-for-agent` label means "Fully specified, ready for an AFK agent". Tickets from `to-tickets` carry it "so an AFK runner picks them up without another pass" — [triage-labels.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/setup-matt-pocock-skills/triage-labels.md); [docs/engineering/triage.md](https://github.com/mattpocock/skills/blob/main/docs/engineering/triage.md)
- Known pitfall: AFK agents polling for `ready-for-agent` also pick up the parent spec and "try to build the whole spec in one run". Workaround: exclude the parent spec in the AFK prompt, or remove the label after `/to-tickets` — [docs/engineering/to-spec.md](https://github.com/mattpocock/skills/blob/main/docs/engineering/to-spec.md)
- "Does this [implement-spec] replace Sandcastle or an AFK script? No… For work that is truly AFK, a deterministic loop (Sandcastle, a shell script, a CI job) is faster, cheaper, and more reliable, because no agent makes the orchestration decisions." — [GH/docs/engineering/implement-spec.md](https://github.com/mattpocock/skills/blob/main/docs/engineering/implement-spec.md)
- Sandcastle: "A TypeScript library that runs your coding agent in a sandbox, so you can leave it to work". Repo created 2026-03-17, latest release v0.19.0 on 2026-12-05. Docs are at aihero.dev/sandcastle — [github.com/mattpocock/sandcastle](https://github.com/mattpocock/sandcastle)
- Subagents for AFK-able tasks inside a session: "Automated review is the standard case" — [PHASE-BOUNDARIES.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/ask-matt/PHASE-BOUNDARIES.md)
- Ralph era: "HITL (Human-in-the-loop): Minimal setup, recommended for learning; AFK: Production-ready, requires more setup". He gets a WhatsApp ping when a loop finishes, and loops usually take 30–45 minutes — [aihero.dev/tips-for-ai-coding-with-ralph-wiggum](https://www.aihero.dev/tips-for-ai-coding-with-ralph-wiggum) (summarising fetch)

### Inferences
- For a benchmark, the "faithful" AFK portion is the implementation of approved tickets. Grilling is human-dependent by construction, so an automated benchmark must either simulate the human (a scripted answerer, or accepting every recommended answer, since questions are worded so that "yes" accepts the recommendation) or supply a fixed answers file.

### Gaps
- No primary statement found on whether he auto-merges AFK PRs. All his materials point to human review before merge.

## 5. How does it differ from heavier SDD tools, and has he commented on SDD as a term?

### Takeaway
He positions his skills explicitly against process-owning frameworks: "GSD, BMAD, and Spec-Kit… take away your control and make bugs in the process hard to resolve". His skills are "small, easy to adapt, and composable". The spec is disposable, not a maintained source of truth. Durable knowledge goes into the glossary and ADRs.

### Cited Findings
- "Developing real applications is hard. Approaches like GSD, BMAD, and Spec-Kit try to help by owning the process. But while doing so, they take away your control and make bugs in the process hard to resolve. These skills are designed to be small, easy to adapt, and composable. They work with any model." — [README](https://github.com/mattpocock/skills/blob/main/README.md)
- Spec lifecycle differs from spec-as-source tools: the spec "goes out of date the first time implementation teaches you something. Treat it as disposable after the work ships" — [docs/engineering/to-spec.md](https://github.com/mattpocock/skills/blob/main/docs/engineering/to-spec.md)
- Curation stance: "If the behaviour composes from existing skills, it does not get a new one". Config options and harness-specific branches are out of scope — [GH/SCOPE.md](https://github.com/mattpocock/skills/blob/main/SCOPE.md)
- The repo's own docs mention SDD tooling only in passing. `grill-with-docs` docs mention running "inside another orchestration layer (a spec-driv…" as a known cause of ADRs not being written — [GH/docs/engineering/grill-with-docs.md](https://github.com/mattpocock/skills/blob/main/docs/engineering/grill-with-docs.md) (line truncated in my grep, so the full sentence was not read)
- Third-party characterisation, not primary: a podcast description says Pocock "explores his new development workflow centered around spec-driven development" — [Podbean episode](https://www.podbean.com/media/share/pb-zhn5d-197308f?download=1) (search snippet only, unverified)

### Inferences
- Compared with Spec Kit, Kiro and BMAD:
  - no constitution file or phase gates enforced by tooling
  - no persistent requirements/design/tasks triad kept in sync
  - no role personas
- Instead: interview-driven alignment, a one-shot PRD-style spec, tickets as a dependency graph in a real issue tracker, and TDD/review skills. The ticket structure (vertical slices with blocking edges, each sized to a fresh context) is the distinctive decomposition unit. Spec Kit's `tasks.md` is more horizontal and file-oriented.

### Gaps
- I found no primary blog post or video by Pocock that discusses "spec-driven development" as a term directly, or that names Kiro. Unverified beyond the README sentence.

## 6. What dates and versions apply?

### Takeaway
The method went through roughly four iterations in 2026:

| Period | State |
|---|---|
| Jan 2026 | Ralph and plan-mode PRD |
| Feb–Apr 2026 | write-a-prd / prd-to-issues / prd-to-plan / grill-me |
| Apr–Jun 2026 | to-prd / to-issues; then v1.0 with ask-matt, `grilling` primitive, implement |
| Jul–Dec 2026 | v1.1+ with to-spec / to-tickets, round-based grilling, implement-spec (v1.3), retro, pr, software-factory |

### Cited Findings
- Geoffrey Huntley's original Ralph post (14 Jul 2025): `while :; do cat PROMPT.md | claude-code ; done`. Key elements:
  - specs written one per file in a specs folder, plus `fix_plan.md`, loaded every loop
  - "One item per loop"
  - backpressure from tests, type checkers and static analysers
  - about 170k usable context, with the main context as a scheduler and subagents doing the expensive work
  - "signs" (prompt tuning when the agent errs)
  - warnings about placeholder implementations and about not using it on existing codebases

  Source: [ghuntley.com/ralph](https://ghuntley.com/ralph/) (summarising fetch)
- Pocock's Ralph articles: `updatedAt` 2026-01-08 — [getting-started-with-ralph](https://www.aihero.dev/getting-started-with-ralph); [tips](https://www.aihero.dev/tips-for-ai-coding-with-ralph-wiggum)
- Skills repo timeline (git history of [mattpocock/skills](https://github.com/mattpocock/skills/commits/main)):

  | Date | Change |
  |---|---|
  | 2026-02-03 | initial (write-a-prd, tdd, request-refactor-plan…) |
  | 2026-02-20 | prd-to-issues |
  | 2026-02-25 | grill-me |
  | 2026-03-02 | prd-to-plan |
  | 2026-03-16 | ubiquitous-language |
  | 2026-04-17 | to-prd / to-issues renames; prd-to-plan removed |
  | 2026-04-28 | moved to `skills/` buckets; setup-matt-pocock-skills; triage |
  | 2026-05-31 | grilling, domain-modeling, codebase-design |
  | 2026-06-10 | implement |
  | 2026-06-17 | ask-matt; v1.0.0 |
  | 2026-07-02 | to-spec / to-tickets unification (v1.1.0, 2026-07-08) |
  | 2026-07-16 | round-based grilling |
  | 2026-08-21 | implement-spec (in-progress) |
  | 2026-08-24 | retro |
  | 2026-09-17 | pr |
  | 2026-09-29 | v1.3.0, implement-spec graduated |
  | 2026-10-29 | v1.3.2 |
  | 2026-10-31 | software-factory (in-progress) |
  | 2026-12-10 | last commit |
- Newsletter reach claimed in the README: "~60,000 other devs" — [README](https://github.com/mattpocock/skills/blob/main/README.md)

### Gaps
- CHANGELOG mentions unreleased changes after v1.3.2 (e.g. research subagents in wayfinder, per `docs/engineering/research.md`). Their release status as of 2026-12-10 was not verified.

## Template packaging notes

To reproduce the **latest (v1.3.2, Dec 2026)** workflow with headless Claude Code. A benchmark could also offer a "Ralph-era (Jan–Apr 2026)" variant, described at the end.

**A. Files to vendor into the template repo**
1. The skills themselves, copied verbatim from `mattpocock/skills@de544d8` into `.claude/skills/<name>/` (or installed with `claude plugin install mattpocock-skills@claude-plugins-official`, but pinning a commit is better for reproducibility).
   - Minimum set:
     - `grilling`
     - `domain-modeling` (with ADR-FORMAT.md, GLOSSARY-FORMAT.md)
     - `grill-with-docs`
     - `to-spec`
     - `to-tickets`
     - `implement`
     - `tdd` (with tests.md, mocking.md)
     - `codebase-design` (with DEEPENING.md, DESIGN-IT-TWICE.md)
     - `code-review`
     - `pr`
   - Optional: `implement-spec`, `retro`, `prototype`, `handoff`, `ask-matt`, `setup-matt-pocock-skills`.
2. The pre-generated output of `/setup-matt-pocock-skills`. Generate it in advance so the benchmark does not run setup interactively:
   - `docs/agents/issue-tracker.md` = the **local markdown** template (`.scratch/<feature>/spec.md`, `.scratch/<feature>/issues/NN-slug.md`, `Status:` lines). This avoids a GitHub dependency.
   - `docs/agents/domain.md` (single-context).
   - Optionally `docs/agents/triage-labels.md`.
   - A `CLAUDE.md` `## Agent skills` block pointing to them.
3. Empty `GLOSSARY.md` and `docs/adr/` at the repo root. A `CODING_STANDARDS.md` is optional; `code-review` will use it if present.
4. Project feedback loops wired as commands: typecheck, single-file test, full test suite, lint. Ideally a pre-commit hook that blocks failing commits (his Ralph tip 5).

**B. Stage prompts (headless `claude -p`; the same session is kept with `--resume`/`--continue` through stages 1–3, because he insists those stay in one unbroken context window)**
1. `/grill-with-docs <feature brief>`. This is a **human gate**, a multi-round Q&A. Headless options:
   - (a) a scripted human: feed the answers from a fixed `answers.md` per benchmark task
   - (b) an auto-accept policy ("yes" to every recommended answer, which the skill's wording supports)
   - (c) a simulated-user LLM

   End by confirming "shared understanding".
2. `/to-spec`. Writes `.scratch/<feature>/spec.md`. **Gate**: the user confirms the test seams. Headless: auto-confirm, or a scripted reply.
3. `/to-tickets`. Proposes the breakdown. **Gate**: "Iterate until the user approves". Headless: auto-approve, or a scripted reply. Writes `.scratch/<feature>/issues/01-….md` and onward.
4. Implementation. Two faithful options:
   - **4a (default HITL path, made headless):** a loop script that for each ticket file with `Status: ready-for-agent` whose `Blocked by` tickets are all resolved, in number order, starts a **fresh** `claude -p "/implement .scratch/<feature>/issues/NN-slug.md"`. The fresh process stands in for `/clear`. `implement` runs `tdd` (whose seam-confirmation gate must be auto-answered or pre-agreed from the spec's seams), runs typecheck and tests, commits, runs `code-review`, and commits fixes. After each run the script marks the ticket resolved (edit `Status:`). Cap the number of iterations.
   - **4b:** a single `claude -p "/implement-spec .scratch/<feature>/spec.md"` session. It needs subagents and git worktrees, and works on an integration branch.
5. Optional `/retro` in the last session, and `/pr` (model-invoked) if the benchmark opens a PR. **Final human gate**: PR review and merge, outside the benchmark or scored by evaluators.

**C. Ralph-era variant (Jan 2026), if benchmarked separately**
- Files: `PRD.md` (or `prd.json` with `{category, description, steps, passes}` items) and an empty `progress.txt`.
- `afk-ralph.sh N`:
  - loops N times running `claude --permission-mode acceptEdits -p "@PRD.md @progress.txt <prompt>"`, optionally inside `docker sandbox run`
  - prompt: pick the highest-priority incomplete task, implement it, run typecheck/test/lint, update the PRD, append to progress.txt, commit, ONLY ONE TASK; output `<promise>COMPLETE</promise>` when all are done
  - grep the output for the sigil and exit
- Run `ralph-once.sh` (a single HITL iteration) first.
- The planning front end of that era: `grill-me` → `write-a-prd` (GitHub issue) → `prd-to-plan` (`./plans/<feature>.md`) or `prd-to-issues`. These skill files can be recovered from git history at commits `985d8fc`, `78649ba`, `4dd409d` and `8e51ff7`.

**D. Fidelity caveats for the benchmark**
- Matt's method is deliberately human-steered at grill, spec-seams, ticket-approval and TDD-seams. Fully headless runs change the method. Record which gate policy was used.
- Single-session features should skip `/to-spec`, according to his own FAQ. The benchmark should decide per task, or always use the multi-session path for comparability.
- Do not let an AFK runner pick up the spec file itself (the known `ready-for-agent` pitfall). Only iterate over `issues/*.md`.
- `progress.txt` is **not** part of the current method. State lives in ticket `Status:` lines and git.
