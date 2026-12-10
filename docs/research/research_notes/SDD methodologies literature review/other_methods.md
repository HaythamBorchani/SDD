# Other SDD methodologies and tools for AI coding agents (excluding Spec Kit, Kiro, BMAD, OpenSpec, Matt Pocock, DeepLearning.AI)

Research date: 2026-12-10. GitHub stats were pulled with `gh api` on this date. Star counts move quickly, so treat them as snapshots.

## Tessl: workflow, spec format (@generate / @test), status in 2026

### Takeaway
Tessl was the main spec-as-source contender in 2025: one spec maps to one generated code file, using `@generate` and `@test` annotations, and `tessl build` regenerates the code. The Framework never left closed beta. In January 2026 the company pivoted to a registry of agent skills. What survives of spec-as-source is a community registry plugin built on OpenSpec (v4.0.0). Tessl is a poor benchmark candidate, apart from the spec-as-source variant noted below.

### Cited Findings
- Tessl announced two products on 16 Sep 2025: the Tessl Framework (closed beta) and the Tessl Spec Registry (open beta, free). The post says specs are stored in the codebase as long-term memory. It does not claim that specs generate code. — [Tessl blog, 2025-09-16](https://tessl.io/blog/announcing-tessls-products-to-unlock-the-power-of-agents)
- Böckeler (Thoughtworks), 15 Oct 2025, described the Framework as follows:
  - It was in private beta, as a CLI that can also run as an MCP server.
  - It was the only one of the three tools reviewed (with Kiro and Spec Kit) that explicitly aimed for spec-anchored work and was exploring spec-as-source.
  - Generated files carry a "generated from spec, do not edit" header.
  - `@generate` and `@test` tags tell Tessl what to produce, and an API section defines the interfaces other code depends on.
  - `tessl build` generates the code. One spec maps to one code file.
  - Regenerating from the same spec gave different results, and making the spec more specific improved repeatability. — [martinfowler.com, "Understanding SDD: Kiro, spec-kit, and Tessl"](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- Böckeler defines three levels: spec-first, spec-anchored and spec-as-source. She warns that spec-as-source may inherit both the rigidity of model-driven development and the non-determinism of LLMs. On Spec Kit she wrote: "I'd rather review code than all these markdown files." — [martinfowler.com](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- Tessl published "Announcing skills on Tessl" on 29 Jan 2026. It is linked as related reading from the 2025 announcement. — [Tessl blog](https://tessl.io/blog/announcing-tessls-products-to-unlock-the-power-of-agents)
- Secondary sources, not verified against a primary source:
  - The 29 Jan 2026 move repositioned Tessl as an "Agent Enablement Platform" built around a registry of over 3,000 versioned agent skills.
  - The Framework never reached general availability.
  - A "software factory" platform was reportedly added on 6 Nov 2026.
  - Sources: [codemyspec Tessl review](https://codemyspec.com/blog/tessl-review); [Security Boulevard, Jun 2026](https://securityboulevard.com/2026/06/7-spec-driven-development-tools-spec-kit-kiro-openspec-tessl-more/)
- The registry package `spec-driven-development/spec-as-source` is at v4.0.0 (Latest; earlier versions 3.1.1, 3.1.0 and 3.0.0). — [Tessl registry README](https://tessl.io/registry/spec-driven-development/spec-as-source/files/README.md)
  - It builds on OpenSpec and adds a schema.
  - Each `openspec/specs/<capability>/spec.md` has YAML frontmatter `targets:` naming the files the spec owns, Purpose and Requirements sections, and requirements written as `### Requirement: <name>`.
  - Each requirement ends with `**Verified by**: [@test] <path>` and has WHEN/THEN scenarios.
  - Its workflow runs in this order:
    1. `spec-as-source-setup` installs CI and pre-commit hooks.
    2. `plan-mode` writes `openspec/PLAN.md`.
    3. For each feature: `prompt-loop`, then `prompt-engineer`, then `openspec-propose`.
    4. `spec-writer` writes the spec.
    5. `openspec-apply-change` or `spec-loop` implements it.
    6. `spec-verify` and `work-review` check the work.
    7. `openspec-archive-change` closes it.
    8. `spec-ci-sync`, `spec-rebuild` and `handoff` cover maintenance.
  - Versions up to 2.2.0 (published under the misspelled name `spec-driven-devlopment`) were archived on 2026-07-16.

### Inferences
- The original Tessl Framework cannot be benchmarked as of Dec 2026: it was never publicly available and appears to be abandoned.
- The surviving "spec-as-source" plugin is in effect OpenSpec plus file ownership and test traceability. It is close to OpenSpec, which is covered elsewhere, so treat it at most as an OpenSpec variant. Its useful idea, `targets` plus `[@test]` traceability enforced by CI, can be borrowed as a feature.

### Gaps
- I found no primary Tessl statement that formally discontinues the Framework. Its status comes from secondary sources.
- I could not get a current primary example of the original `@generate` / `@use` / `@test` spec file syntax. The detail above comes from Böckeler's description.

## Agent OS (Builder Methods, Brian Casel): layers, commands, versions

### Takeaway
Agent OS has three layers: standards (how we build), product (mission, roadmap, tech stack) and specs. Between v1 and v2 it was a full SDD pipeline from plan to implementation. v3 (2026-01-20) deliberately removed the implementation and orchestration phases. It now covers standards discovery and injection, product planning, and spec shaping inside Claude Code's Plan Mode. As of v3 it is a standards and context layer, not a complete workflow.

### Cited Findings
- Repo `buildermethods/agent-os`: 5,682 stars, created 2025-07-16, last push 2026-10-07, latest release v3.0.0 on 2026-01-20. — [GitHub](https://github.com/buildermethods/agent-os) (gh api, 2026-12-10)
- Version history — [Agent OS CHANGELOG](https://raw.githubusercontent.com/buildermethods/agent-os/main/CHANGELOG.md):
  - **v1.0.0 (2025-07-21):** commands `plan-product`, `create-spec`, `execute-tasks` and `analyze-product`. Product docs were mission, roadmap and decisions. Standards covered tech stack, code style and best practices.
  - **v1.1 to v1.4 (Jul–Aug 2025):** added a TDD task loop and Claude Code subagents (test-runner, context-fetcher, git-workflow, file-creator, date-checker, project-manager), plus a base install with per-project installs.
  - **v2.0 (2025-10-07):** added multi-agent and single-agent modes.
  - **v2.1 (2025-10-21):** split the workflow into six phases: `plan-product` → `shape-spec` → `write-spec` → `create-tasks` → `implement-tasks` / `orchestrate-tasks`. Added Claude Code Skills support.
  - **v3.0 (2026-01-20):**
    - Added `/discover-standards`, `/inject-standards` (driven by an `index.yml`) and a script that syncs standards back to base profiles.
    - `/shape-spec` now enhances Plan Mode and saves the plan to the spec folder.
    - Removed the implementation and orchestration phases. The stated rationale is that "modern AI coding tools now handle spec writing, task breakdown, and orchestration well."
- Current workflow, in order — [buildermethods.com/agent-os/workflow](https://buildermethods.com/agent-os/workflow):
  1. `/discover-standards` interactively extracts codebase patterns into concise standards files.
  2. `/inject-standards` loads the relevant standards into context.
  3. `/plan-product` writes the mission, roadmap and tech stack through an interactive conversation.
  4. `/shape-spec` asks structured questions in plan mode, saves the spec to files, and has the human approve the plan before executing it.
- Supported tools: Claude Code (recommended), Cursor, Windsurf, Codex, and any agent that can read files. Outputs are markdown files under an `agent-os/` directory. — [buildermethods.com/agent-os](https://buildermethods.com/agent-os)

### Inferences
- Human gates in v3 are the interactive Q&A steps plus Plan Mode approval. There is no formal validation or definition-of-done artifact.
- For benchmarking, v2.1 is the "full" Agent OS pipeline and v3 is "standards plus native plan mode". The v3 retreat is itself evidence that agent-native planning is absorbing SDD scaffolding.

### Gaps
- The docs pages fetched did not show exact v3 paths (for example `agent-os/standards/`, `agent-os/product/`, `agent-os/specs/<date>-<name>/`). The changelog is inconsistent between `.agent-os/` and `agent-os/`.

## Other candidates: workflow, artifacts and gates

### Takeaway
Three candidates are both serious and distinct:
- **Superpowers** (obra): skills-based brainstorm → plan → TDD execution with per-task subagent review. It is now the most widely adopted agent-workflow framework by far.
- **Google Conductor**: a persistent context directory plus per-track `spec.md` and `plan.md`, with revert and review.
- **PRP / context engineering** (Wirasm, Cole Medin): a single dense "PRD + codebase intelligence + validation commands" document.

Harper Reed's workflow and Anthropic's own "interview me → SPEC.md → fresh session" are lightweight baselines worth including as low-ceremony controls. cc-sdd and spec-workflow-mcp are Kiro clones, so they are near-duplicates.

### Cited Findings

**Superpowers (Jesse Vincent, obra/superpowers)**
- Repo: 335,980 stars, created 2025-10-09, pushed 2026-12-10, latest release v7.0.2 on 2026-11-03. It describes itself as "an agentic skills framework & software development methodology". — [GitHub](https://github.com/obra/superpowers) (gh api, 2026-12-10)
- Skills auto-activate in this order — [README](https://github.com/obra/superpowers):
  1. `brainstorming`: asks questions and plays back its understanding. Small changes are agreed in chat. Projects get a written design document, shown to the human in chunks for sign-off.
  2. `using-git-worktrees`: runs after design approval. It creates a branch and worktree and verifies a clean test baseline.
  3. `writing-plans`: breaks the work into tasks of about 2–5 minutes, each with exact file paths, code and verification steps.
  4. `subagent-driven-development` (a fresh subagent per task, with review after each) or `executing-plans` (inline, one review at the end).
  5. `test-driven-development`: enforces RED-GREEN-REFACTOR.
  6. `requesting-code-review`: runs between tasks. "Critical issues block progress."
  7. `finishing-a-development-branch`: verifies the tests and offers merge, PR, keep or discard.
- Supported agents: Claude Code, Codex, Cursor, Gemini CLI, Copilot CLI, OpenCode, Antigravity and roughly ten others. — [README](https://github.com/obra/superpowers)
- The plan is saved to `docs/superpowers/plans/YYYY-MM-DD-<feature-name>.md`. — [writing-plans SKILL.md](https://raw.githubusercontent.com/obra/superpowers/main/skills/writing-plans/SKILL.md)
  - The header has Goal, Architecture, Tech Stack, Spec (a link to the design doc), Global Constraints (copied verbatim from the spec), and Review Focus (likely failure inputs, each mapped to a test).
  - Each task lists Files (Create / Modify / Test) and Interfaces, then five steps: write the failing test → run it and see it fail → write minimal code → run it and see it pass → commit.
  - Gate: the human reviews the plan and picks subagent-driven or native execution.
- Human gates overall: design sign-off, plan approval ("go"), blocking critical review issues, and the finish choice. — [README](https://github.com/obra/superpowers)

**Google Conductor (gemini-cli-extensions/conductor)**
- Repo: 3,871 stars, created 2025-12-17, pushed 2026-09-01, latest release conductor-v0.4.1 on 2026-03-11. Originally for Gemini CLI, it now targets Antigravity and Claude Code. It credits Keith Ballinger's original `.conductor` project. Tagline: "Measure twice, code once." — [GitHub](https://github.com/gemini-cli-extensions/conductor)
- Commands, in order:
  1. `/conductor:conductor-setup` runs once per project. It writes `conductor/product.md`, `product-guidelines.md`, `tech-stack.md`, `workflow.md`, `code_styleguides/` and `tracks.md`.
  2. `/conductor:conductor-new-track` creates a feature or bug track: `conductor/tracks/<id>/spec.md`, `plan.md` and `metadata.json`.
  3. `/conductor:conductor-implement` works through the approved plan, checks off tasks, and syncs the context files when done.
  4. `/conductor:conductor-status`, `-revert` (by track, phase or task, using git) and `-review` (appends a "Review Fixes" phase to `plan.md`).
  - Gate: the human approves the plan before implementation.
  - TDD is a team preference set in `workflow.md`. — [GitHub](https://github.com/gemini-cli-extensions/conductor)

**PRP: Product Requirement Prompts (Rasmus Widing / Wirasm) and Cole Medin's context-engineering template**
- `Wirasm/PRPs-agentic-eng`: 2,271 stars, created 2025-06-21, pushed 2026-10-02, no releases. "PRP = PRD + curated codebase intelligence + agent/runbook", in three layers: Context, Patterns and Validation (executable commands). — [GitHub](https://github.com/Wirasm/PRPs-agentic-eng)
- Current commands — [GitHub](https://github.com/Wirasm/PRPs-agentic-eng):
  - Large features: `/prp-prd` → `/prp-plan` → `/prp-implement` → `/prp-review`.
  - Medium features: `/prp-plan` → `/prp-implement`.
  - `/prp-issue` covers issue to PR.
  - `/prp-loop --validate "<cmd>"` loops until the command exits 0.
  - `/prp-orchestrate` coordinates parallel worktrees.
  - Artifacts now live outside the repo, in `~/.prp/<project-key>/{prds,plans,research,reports,reviews,...}`.
  - Legacy templates are in `old-prp-commands/PRPs/templates/` (`prp_base.md`, `prp_story_task.md`, `prp_planning.md`).
- `coleam00/context-engineering-intro`: 13,929 stars, created 2025-07-02, last push 2026-03-16. — [GitHub](https://github.com/coleam00/context-engineering-intro)
  - Workflow:
    1. Write `CLAUDE.md` (global rules).
    2. Write `INITIAL.md` with FEATURE, EXAMPLES, DOCUMENTATION and OTHER CONSIDERATIONS.
    3. Put reference code in `examples/`.
    4. `/generate-prp INITIAL.md` researches the codebase and docs and writes `PRPs/<feature>.md` from `PRPs/templates/prp_base.md`, with a 1–10 confidence score.
    5. `/execute-prp` implements the plan and loops on the validation gates (test and lint commands) until they pass.
  - The README does not credit Widing explicitly, though the PRP concept originates in Wirasm's repo, which is older (2025-06-21 versus 2025-07-02).

**Anthropic Claude Code recommended workflow** (official docs, current version)
- Docs: [code.claude.com best practices](https://code.claude.com/docs/en/best-practices)
  - When requirements are unclear, prompt: "Interview me until you could write the spec, then write it to SPEC.md." Claude asks multiple-choice questions until the answers add up to a spec.
  - Then "start a fresh session to build from it", so the build begins with clean context and a written definition of done.
  - Finally, "use a subagent to review the … diff against SPEC.md, check every requirement is implemented and the listed edge cases have tests."
- Before leaving a task to run on its own, the docs ask: "Does it know what done looks like? A goal condition, a spec file, or a failing test." Deterministic rules go in hooks, and path-scoped rules in `.claude/rules/`. — [same page](https://code.claude.com/docs/en/best-practices)
- The current page says vague prompts are "completely fine" when exploring, and that defaults (auto mode, subagents, auto-compaction) often suffice. — [same page](https://code.claude.com/docs/en/best-practices)

**Harper Reed's LLM codegen workflow** (blog, 2025-02-16)
- Docs: [harper.blog](https://harper.blog/2025/02/16/my-llm-codegen-workflow-atm/)
  1. **Idea honing:** a chat LLM asks "one question at a time" and then compiles `spec.md`.
  2. **Planning:** a reasoning model turns the spec into a blueprint of small iterative steps written as codegen prompts, in a TDD or non-TDD variant. This gives `prompt_plan.md`, plus a `todo.md` checklist.
  3. **Execution:** the human feeds the prompts one at a time to Claude or Aider and runs the tests after each.
  - Brownfield variant: repomix context → generated `code-review.md`, `missing-tests.md` and issues.
  - Gates are informal: the human ends the brainstorm, reviews the plan and verifies each step.

**Kiro-clone harnesses (near-duplicates)**
- `gotalab/cc-sdd`: 3,801 stars, created 2025-07-17, latest release v3.1.0 on 2026-09-23. — [GitHub](https://github.com/gotalab/cc-sdd)
  - Kiro-style `requirements.md` (EARS) → `design.md` (with a File Structure Plan) → `tasks.md`, run as skills: `kiro-discovery` → `kiro-steering` → `kiro-spec-init` → `-requirements` → `kiro-validate-gap` → `-design` → `-tasks` → `kiro-impl`.
  - In v3, `kiro-impl` runs long autonomous work with a fresh TDD implementer and an independent reviewer per task.
  - Humans approve at phase gates.
  - "Existing Kiro specs remain compatible." Supports 8 agents.
- `Pimzino/spec-workflow-mcp`: 4,305 stars, created 2025-08-07, last push 2026-07-03. — [GitHub](https://github.com/Pimzino/spec-workflow-mcp)
  - An MCP server implementing Requirements → Design → Tasks, with steering documents.
  - Artifacts live in `.spec-workflow/{specs,steering,approvals,archive,templates}`.
  - Approvals and revision feedback happen in a web dashboard or a VS Code extension.

**Thoughtworks Technology Radar context**
- SDD as a technique entered the Radar in Assess (Nov 2025), compared Kiro, spec-kit and Tessl, and was skeptical of their "elaborate and opinionated workflows". — [Thoughtworks Radar: spec-driven development](https://www.thoughtworks.com/radar/techniques/spec-driven-development)
- The April 2026 Radar put GitHub Spec Kit in Assess and warned of "instruction bloat" leading to context rot. — [Radar: GitHub Spec Kit](https://www.thoughtworks.com/radar/languages-and-frameworks/github-spec-kit)
- OpenSpec moved to Trial. — [Radar: OpenSpec](https://www.thoughtworks.com/radar/tools/openspec)
- None of the other tools in these notes had a Radar blip that I could find.

### Inferences
- **Benchmark-worthy and distinct:**
  1. **Superpowers.** Its distinguishing traits are skills that auto-trigger, worktree isolation, very small TDD tasks, and a fresh subagent plus reviewer per task. Its adoption dwarfs all other entries.
  2. **Conductor.** Its distinguishing traits are a persistent product, tech-stack and workflow context, per-track `spec.md` and `plan.md`, and git-aware revert by task or phase. It is structurally the closest to this repo's own template (`specs/` constitution plus dated feature folders), which makes it a useful direct comparator.
  3. **PRP (Wirasm current version, or Cole Medin as the simplest packaging).** Its distinguishing traits are a single context-dense document with executable validation gates and a confidence score. Pick one variant, not both. Cole Medin's is easier to package as a template, and Wirasm's is the actively maintained one.
  4. **Low-ceremony baselines:** the Anthropic "interview → SPEC.md → fresh session → subagent review" flow and/or Harper Reed's `spec.md` / `prompt_plan.md` / `todo.md`. These control for whether heavy SDD adds value, which is the core question raised by Böckeler and Thoughtworks.
- **Agent OS:** v2.1 is a near-duplicate of the Spec Kit / Kiro pipelines. v3 is a standards layer plus plan mode, close to the Anthropic baseline. Include it only if "standards discovery" is a dimension of the benchmark.
- **Skip as near-duplicates:** cc-sdd and spec-workflow-mcp (Kiro clones), and Tessl's spec-as-source plugin (an OpenSpec variant). Skip the Tessl Framework because it is unavailable.

### Gaps
- The following were not verified in this session because of the tool-call budget. Treat them as unconfirmed leads, not findings:
  - Traycer (plan/phase-based VS Code extension)
  - JetBrains Junie spec or plan features
  - Cursor Plan Mode and Windsurf planning
  - Augment and Zencoder spec features
  - Microsoft offerings beyond Spec Kit
  - BDD/Gherkin-as-spec with agents
- Agent-native plan modes (Cursor, Windsurf, Claude Code) look like features rather than methodologies. They are probably best represented by the Anthropic baseline.
- I did not confirm Superpowers' path for brainstorming design docs. By analogy with the plans path it is likely `docs/superpowers/specs/`, but this is unverified.
- No release or version info was found for spec-workflow-mcp or the PRP repos, which have no GitHub releases.
- The Superpowers star count (about 336k) is unusually high. It was taken directly from the GitHub API on 2026-12-10, but the report writer may want to sanity-check it.
