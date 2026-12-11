# Kiro Specs (AWS / Amazon): spec-driven development methodology

Research date: 2026-12-10. All kiro.dev doc pages were read on this date. Several carry "Page updated" stamps from August to November 2026. Kiro changes fast, so treat every product detail below as a snapshot of December 2026.

## Q1. Phases and artifacts: what goes in requirements.md, design.md and tasks.md (EARS, user stories, acceptance criteria)

### Takeaway
A Kiro spec is a folder `.kiro/specs/<feature-name>/` holding three markdown files written in a fixed order: `requirements.md` (user stories plus EARS acceptance criteria), then `design.md` (architecture, sequence diagrams, data models, error handling, testing strategy), then `tasks.md` (a numbered checkbox implementation plan; each task cites the acceptance criteria it covers). The official docs describe what each file contains but publish almost no full templates. The exact formats are documented mainly in publicly circulated, unofficial copies of Kiro's spec-agent system prompt.

### Cited Findings
- **Official definition.** Specs are "structured artifacts" that turn a high-level idea into an implementation plan with tracked tasks. They exist for features and for bug fixes. There are three core files: `requirements.md` ("user stories, acceptance criteria, and structured requirements"; Bugfix Specs use `bugfix.md` instead), `design.md` ("technical architecture, sequence diagrams, data flow, error handling, and testing strategy") and `tasks.md` ("discrete, trackable tasks"). — [Kiro docs: Specs](https://kiro.dev/docs/specs/)
- **Three-phase workflow:** (1) requirements or bug analysis, (2) design, (3) tasks, with status updates as work progresses. — [Kiro docs: Specs](https://kiro.dev/docs/specs/)
- **Folder and naming.** Artifacts are saved to `.kiro/specs/`. — [Kiro docs: Quick Spec](https://kiro.dev/docs/specs/quick-spec/). The unofficial prompt gives the path as `.kiro/specs/{feature_name}/` with `feature_name` in kebab-case. — [Gist "Kiro Spec Agent System Prompt" (notdp)](https://gist.github.com/notdp/19822831b54190bd9c6b34f6b69fadeb)
- **Requirements phase (official).** Kiro generates `requirements.md` from the prompt, "with user stories, acceptance criteria, EARS-format behaviors, and edge cases." — [Kiro docs: Requirements-First](https://kiro.dev/docs/specs/feature-specs/requirements-first/)
- **EARS pattern as Kiro documents it:** `WHEN [condition/event] THE SYSTEM SHALL [expected behavior]`. Example: "WHEN a user submits a form with invalid data THE SYSTEM SHALL display validation errors next to the relevant fields". The docs claim four benefits: clarity, testability, traceability and completeness. — [Kiro docs: Feature Specs](https://kiro.dev/docs/specs/feature-specs/)
- **Official verbatim requirements excerpt:**
  ```
  ## User Authentication
  ### User Registration
  WHEN a user submits valid registration data THE SYSTEM SHALL create a new user account
  WHEN a user submits an email that already exists THE SYSTEM SHALL display "Email already registered" error
  ```
  — [Kiro docs: Requirements-First](https://kiro.dev/docs/specs/feature-specs/requirements-first/)
- **Launch description.** From one prompt (for example "Add a review system for products"), Kiro generates user stories, each with EARS acceptance criteria that cover edge cases, "making prompt assumptions explicit." — [Kiro blog: Introducing Kiro, 2025-07-14](https://kiro.dev/blog/introducing-kiro/)
- **Requirements template from the unofficial prompt:**
  - a "Requirements Document" title, then an Introduction, then numbered requirements;
  - each requirement has a user story, "As a [role], I want [feature], so that [benefit]";
  - each requirement has numbered acceptance criteria in EARS form, "WHEN [event] THEN [system] SHALL [response]";
  - the agent drafts from the rough idea **without** first asking a series of questions, and avoids exploring code at this stage.

  — [Gist (notdp)](https://gist.github.com/notdp/19822831b54190bd9c6b34f6b69fadeb)
- **Independent confirmation of the format.** Böckeler (Thoughtworks) saw requirements as "a list of user stories in 'As a…' form, each with acceptance criteria in 'GIVEN… WHEN… THEN…' form." Her paraphrase says GIVEN/WHEN/THEN, while the Kiro docs say WHEN/SHALL. — [Böckeler, martinfowler.com, 2025-10-15](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- **Optional requirements check.** "Analyze Requirements" runs after requirements and before design. It looks for logical inconsistencies, ambiguous terms, conflicting functional and non-functional constraints, unstated assumptions, and missing edge cases such as failure modes and concurrent access. It reasons across all requirements together, which can take minutes. It streams clarifying questions into chat, each naming the requirements involved and offering suggested fixes, and updates `requirements.md` as questions are resolved. It works only on feature specs: IDE 1.4.215+ shows an error for Bugfix Specs. — [Kiro docs: Analyze Requirements](https://kiro.dev/docs/specs/analyze-requirements/)
- **EARS (primary source).** Alistair Mavin and colleagues developed EARS at Rolls-Royce while analysing airworthiness regulations for a jet engine control system; it was first published in 2009. The generic clause order is "While <optional pre-condition>, when <optional trigger>, the <system name> shall <system response>". There are six patterns:
  - Ubiquitous: "The <system> shall …"
  - State-driven: "While …"
  - Event-driven: "When …"
  - Optional feature: "Where …"
  - Unwanted behaviour: "If <trigger>, then the <system> shall …"
  - Complex: a combination of the above.

  — [alistairmavin.com/ears](https://alistairmavin.com/ears/)

### Inferences
- Kiro uses a narrow subset of EARS: mostly the event-driven WHEN pattern, plus IF/THEN for errors in practice. The docs show only WHEN…SHALL. Kiro also writes "THE SYSTEM" where EARS would name the system. A faithful template should allow all five EARS keywords but use WHEN…SHALL by default.
- Acceptance criteria are numbered per requirement (Requirement 1 → criteria 1.1, 1.2…). That numbering is what makes task-to-requirement traceability possible (see Q2).

### Gaps
- No official, complete `requirements.md` template exists on kiro.dev (checked: Specs, Feature Specs, Requirements-First, Quick Spec, Best Practices). The full template comes only from unofficial prompt extractions.
- I could not confirm the exact citation of the original EARS paper (Mavin, Wilkinson, Harwood, Novak, "Easy Approach to Requirements Syntax (EARS)", IEEE RE 2009) from a primary page in this session. The alistairmavin.com page does not give the venue.

## Q2. Design doc contents, task derivation and traceability

### Takeaway
`design.md` follows a standard section set: Overview, Architecture, Components and Interfaces, Data Models, Error Handling and Testing Strategy, with Mermaid diagrams. When property-based testing is used it also lists "correctness properties". `tasks.md` is a coding-only, two-level checkbox list. Each task ends with a `_Requirements: X.Y_` reference, and tasks can be marked optional and can depend on one another. Kiro can run them one at a time or in dependency "waves".

### Cited Findings
- **Design phase (official).** After requirements are confirmed, Kiro generates `design.md` "covering architecture, sequence diagrams, data models, technology choices, error handling, and testing strategy." — [Kiro docs: Requirements-First](https://kiro.dev/docs/specs/feature-specs/requirements-first/)
- **At launch,** Kiro "analyzes the codebase and approved requirements" to produce a design with data flow diagrams, TypeScript interfaces, database schemas and API endpoints. — [Introducing Kiro](https://kiro.dev/blog/introducing-kiro/)
- **Required design sections in the unofficial prompt:** Overview, Architecture, Components and Interfaces, Data Models, Error Handling, Testing Strategy. Research needs are identified and the research is done inside the conversation, with findings summarized and sourced and no separate research files. Mermaid diagrams are suggested. — [Gist (notdp)](https://gist.github.com/notdp/19822831b54190bd9c6b34f6b69fadeb)
- **Observed design.** In one retained attempt, Böckeler's design included a component architecture diagram and sections for Data Flow, Data Models, Error Handling, Testing Strategy, Implementation Approach and Migration Strategy. She was "not sure whether this structure is consistent." — [Böckeler](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- **Design-First detail levels.** *High Level Design* covers the architecture diagram, component descriptions, technical approach and non-functional properties. *Low Level Design* covers algorithmic pseudocode, interface definitions and contracts, key data structures and non-functional properties. — [Kiro docs: Design-First](https://kiro.dev/docs/specs/feature-specs/tech-design-first/)
- **Correctness properties in design.** During design, Kiro analyzes requirements, extracts testable properties and generates test cases. Hovering over a property shows its link to the original requirement and its linked task. — [Kiro docs: Correctness](https://kiro.dev/docs/specs/correctness/)
- **Tasks (official).** Tasks are "discrete, trackable implementation tasks, their dependencies, and whether each is optional or required." At the tasks gate you "review the task breakdown, adjust priorities, and mark optional tasks." — [Kiro docs: Requirements-First](https://kiro.dev/docs/specs/feature-specs/requirements-first/)
- **Tasks at launch.** Kiro breaks the design into tasks and sub-tasks, orders them by dependency and "links each to a requirement." Tasks can include unit and integration tests, loading states, responsive design and accessibility. — [Introducing Kiro](https://kiro.dev/blog/introducing-kiro/)
- **Tasks format in the unofficial prompt:**
  - a numbered checkbox list with at most two levels; sub-tasks use decimals (2.1);
  - each task cites sub-requirements as `_Requirements: 1.1_`;
  - **only coding tasks** (writing, modifying or testing code). No user acceptance testing, deployment, metrics, documentation or similar;
  - tests may cover end-to-end flows, but the agent does not run the app to test them;
  - work is incremental and test-driven, and the plan ends by wiring components together with "no orphaned code".

  — [Gist (notdp)](https://gist.github.com/notdp/19822831b54190bd9c6b34f6b69fadeb)
- **Traceability, independent view.** Tasks are "a list of TODO items, each traced to requirement numbers". The UI runs tasks one at a time and lets you review each task's changes. — [Böckeler](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- **Optional tasks** were added between the July 2025 preview and GA ("made specs more flexible with optional tasks"). — [Kiro blog: GA, 2025-11-17](https://kiro.dev/blog/general-availability/)
- **Parallel "waves".** With "run all tasks", Kiro builds a dependency graph. Wave 1 is the tasks with no dependencies, and so on. "Waves execute sequentially; tasks within a wave execute concurrently." Available in IDE, CLI, Web and Mobile. — [Kiro docs: Specs](https://kiro.dev/docs/specs/)

### Inferences
- The traceability chain is requirement ID → acceptance criterion number → `_Requirements: X.Y_` on a task → (optionally) a correctness property linked to both. In Kiro the IDE renders these links. In a plain-markdown reproduction they are only conventions, so a benchmark harness would need its own script to check that every criterion is cited by some task.
- The "optional" marker is shown in the UI. Unofficial reproductions commonly use `- [ ]*`, but I found no official doc of the syntax (see Gaps).

### Gaps
- The official docs give no `design.md` or `tasks.md` template. The section list and `_Requirements:_` syntax come from the unofficial prompt and from independent observation.
- The exact markdown syntax for optional tasks and dependencies in `tasks.md` is not officially documented. The cc-sdd third-party template uses `(P)` for parallel tasks ([search result: cc-sdd templates](https://cdn.jsdelivr.net/npm/cc-sdd@2.0.0/templates/agents/codex/commands/kiro-spec-tasks.md)), which is not Kiro's own syntax.

## Q3. Steering files, agent hooks, property-based testing: how they fit the method

### Takeaway
Steering is Kiro's persistent project context: `product.md`, `tech.md` and `structure.md` in `.kiro/steering/`, with four inclusion modes. It is the equivalent of a constitution or memory bank and is loaded into every spec phase. Hooks are event-triggered automations (shell commands or agent prompts) defined in `.kiro/hooks/*.json`. They are optional quality enforcement, not part of the spec phases. Property-based testing (GA, November 2025) turns EARS criteria into "for any…" properties and generated tests. It is Kiro's "spec correctness" mechanism and is IDE-only.

### Cited Findings
- **Foundational steering files** live in `.kiro/steering/` and are included in every interaction by default:
  - `product.md`: purpose, target users, key features, business objectives;
  - `tech.md`: frameworks, libraries, tools, technical constraints;
  - `structure.md`: file organization, naming, import patterns, architecture.

  The IDE can generate them ("Generate Steering Docs"). — [Kiro docs: Steering](https://kiro.dev/docs/steering/)
- **Steering scopes:** workspace `.kiro/steering/`, global `~/.kiro/steering/` (workspace wins on conflict), and team distribution via MDM or Group Policy. — [Kiro docs: Steering](https://kiro.dev/docs/steering/)
- **Inclusion modes** are set in YAML front matter, which must be the first content in the file:
  - `inclusion: always` (the default);
  - `inclusion: fileMatch` with `fileMatchPattern: "components/**/*.tsx"`;
  - `inclusion: manual` (pulled in with `#name` in chat);
  - `inclusion: auto` (needs `name` and `description`; loaded when the request matches the description).

  CLI V1/V2 load only `always` files; CLI V3 supports all four modes. — [Kiro docs: Steering](https://kiro.dev/docs/steering/)
- **File references:** `#[[file:<path>]]`, line ranges `#[[file:<path>:<start>-<end>]]`, and `#[[folder:<path>]]`. **AGENTS.md** is supported and always included, and is also discovered in subdirectories. — [Kiro docs: Steering](https://kiro.dev/docs/steering/)
- **Steering best practices:** one domain per file, explain the reasoning behind rules, include examples, never include secrets, and review steering like code. — [Kiro docs: Steering](https://kiro.dev/docs/steering/)
- **Böckeler on steering.** She calls it Kiro's "memory bank". Its contents are flexible, "the workflow doesn't depend on specific files", and the default generation creates `product.md`, `structure.md` and `tech.md`. — [Böckeler](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- **Hooks (current, December 2026).** A hook runs a shell command or an agent prompt when an event occurs. Triggers use PascalCase, for example `PostFileSave`, `PreToolUse`, `PostToolUse`, `Stop`. Hooks live in `.kiro/hooks/<id>.json` as `{"version":"v1","hooks":[{name, trigger, matcher?, action:{type:"command"|"agent",...}, timeout?, enabled?, confirm?}]}`. Command hooks receive session context as JSON on STDIN, with a 60 s default timeout. — [Kiro docs: Hooks](https://kiro.dev/docs/hooks/)
- **Hooks at launch (2025)** were described as agents that run in the background on file save, create or delete, or manually. Examples: update the test file when a React component is saved, refresh the README when API endpoints change, scan for leaked credentials before a commit. Hooks can be committed to Git so the whole team runs the same checks. — [Introducing Kiro](https://kiro.dev/blog/introducing-kiro/)
- **Property-based testing (PBT):**
  - Kiro extracts properties from EARS requirements and decides which are testable. Example: "For any authenticated user and any active listing, the user can view that listing."
  - PBT is optional by default, so the core implementation can be built first.
  - Generated tests run hundreds or thousands of random inputs, and failures are "shrunk" to a minimal counterexample.
  - On failure, Kiro asks the user to choose: update the implementation, adjust the test, or refine the requirement.
  - It is IDE-only.
  - Its stated limits: "evidence of correctness, not proof"; weak properties can pass; external or non-deterministic behaviour may need mocks.

  — [Kiro docs: Correctness](https://kiro.dev/docs/specs/correctness/)
- **PBT was released at GA (2025-11-17).** On a failing case Kiro may update the implementation or "surface options to fix the spec, code, or PBT itself." — [Kiro GA blog](https://kiro.dev/blog/general-availability/); technical background in [Kiro blog: Does your code match your spec? (Aaron Eline, 2025-11-17)](https://kiro.dev/blog/property-based-testing/). That post's example property is "no two directions are ever green at the same time." It reports no bug-finding statistics.
- **Security hardening (research prototype, 2026-10-30).** A Kiro Power `harden-spec` runs after functional EARS requirements are written. It flags weakness classes using 60 CWE mappings, then appends EARS items tagged `[SECURITY: …]` with proposal IDs. It only adds lines to `requirements.md`. Clauses repeated across requirements can move to a "Security Baseline (Cross-Cutting)" section. The authors call it a hypothesis and give no quantitative results. — [Kiro blog: Spec it safe](https://kiro.dev/blog/spec-it-safe/)

### Inferences
- In method terms, Kiro has **three layers**:
  1. steering, which is persistent and project-wide (the "constitution");
  2. specs, which are per feature;
  3. hooks, which are event-driven guardrails.

  Only layer 2 has phase gates. A benchmark template can map steering to CLAUDE.md or imported files, and hooks to Claude Code hooks in `.claude/settings.json`.
- PBT closes the loop from requirement to test, but only inside the IDE. A Claude Code reproduction can only imitate it by having design.md list "Correctness Properties" (each referencing an acceptance criterion) and having tasks write property tests with a library such as Hypothesis or fast-check.

### Gaps
- The full list of hook trigger types is on a separate "Hook triggers" page I did not open. Launch-era triggers (file create/delete, manual, and others) may have been renamed.
- No official doc says where correctness properties are stored (presumably in `design.md`). The Correctness page does not say.
- The New Stack headline "[AWS Kiro brings automated reasoning to agentic development](https://thenewstack.io/aws-kiro-brings-automated-reasoning-to-agentic-development/)" suggests automated reasoning is used in requirement analysis. I did not read the article, and the official Analyze Requirements page does not say which reasoning method it uses.

## Q4. Human approval gates; iteration and spec sync

### Takeaway
A standard Feature Spec has three explicit human gates: after requirements, after design, and after tasks. Then comes per-task review during execution, where the agent is told to stop after each task. Iteration means editing an upstream file and asking Kiro to propagate the change downstream, then pressing **Sync Files** on `tasks.md` to add new tasks and mark finished ones complete. "Spec sync" is manual and agent-assisted, not automatic.

### Cited Findings
- **Gates (Requirements-First).** Each phase is gated on review. You iterate on requirements, then confirm them before design begins. You review the design for feasibility. You review the task breakdown, adjust priorities and mark optional tasks before implementation. — [Kiro docs: Requirements-First](https://kiro.dev/docs/specs/feature-specs/requirements-first/)
- **Gates (Design-First).** "Confirm when the architecture meets your needs", then review and confirm the derived requirements before tasks are generated. — [Kiro docs: Design-First](https://kiro.dev/docs/specs/feature-specs/tech-design-first/)
- **Review UI.** A floating **Review** button on requirements, design, bugfix and behavior documents opens Markdown Review. You comment on specific passages and send all comments to Kiro at once. — [Kiro docs: Specs](https://kiro.dev/docs/specs/)
- **Gate mechanics in the unofficial prompt.** After every document update the agent calls a `userInput` tool and must keep revising until it gets explicit approval:
  - "Do the requirements look good? If so, we can move on to the design." (reason `spec-requirements-review`)
  - "Does the design look good? If so, we can move on to the implementation plan." (`spec-design-review`)
  - "Do the tasks look good?" (`spec-tasks-review`)

  The agent may return to earlier phases if gaps appear. — [Gist (notdp)](https://gist.github.com/notdp/19822831b54190bd9c6b34f6b69fadeb)
- **Execution rules in the unofficial prompt:** read all three files first; start with sub-tasks; do **one task at a time**, verify it against its requirements, then **stop for user review** without continuing automatically; if no task is named, recommend the next one; answer questions about tasks without executing anything. — [Gist (notdp)](https://gist.github.com/notdp/19822831b54190bd9c6b34f6b69fadeb)
- **Two more ways to run tasks.** You can run all tasks in waves ([Kiro docs: Specs](https://kiro.dev/docs/specs/)). The launch UI also let you review code diffs and agent execution history per task ([Introducing Kiro](https://kiro.dev/blog/introducing-kiro/)).
- **Iteration, Requirements-First.** Edit `requirements.md`, or ask Kiro in a spec session to add requirements. Then ask Kiro to update `design.md`. Then choose **Sync Files** in `tasks.md` to create tasks for the new requirements. — [Kiro docs: Best Practices](https://kiro.dev/docs/specs/best-practices/)
- **Iteration, Design-First.** Edit or revise `design.md`, ask Kiro to validate and regenerate requirements, then Sync Files. You cannot switch workflows on an existing spec. — [Kiro docs: Best Practices](https://kiro.dev/docs/specs/best-practices/)
- **Marking completed work.** Use Sync Files or ask "Check which tasks are already complete", for example when a teammate or an earlier session already did some of the work. — [Kiro docs: Best Practices](https://kiro.dev/docs/specs/best-practices/)
- **Launch claim:** "Kiro's specs stay synced with your evolving codebase." Developers can change code and ask Kiro to update the specs, or edit the specs to refresh tasks. — [Introducing Kiro](https://kiro.dev/blog/introducing-kiro/)
- **Spec-first, not spec-anchored.** Böckeler classifies Kiro as mostly "spec-first": all examples use a spec for one task or story, with no description of keeping specs over time. — [Böckeler](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- **"Approve for me" (2026-11-10)** auto-approves **tool permissions** using an LLM judge. It does not auto-approve spec phase gates. — [Kiro blog: Approve for me](https://kiro.dev/blog/introducing-approve-for-me/)

### Inferences
- "Spec sync" in Kiro is a propagation procedure, not a guarantee: upstream edit → agent regenerates downstream → Sync Files. A benchmark template should encode it as an explicit "change request" prompt that updates the files in order, requirements → design → tasks.
- The launch claim of specs "staying synced" is stronger than what the docs describe, which is manual triggering.

### Gaps
- I found no official statement on whether Kiro updates `requirements.md` or `design.md` by itself when implementation diverges, without the user asking.

## Q5. Variants: feature vs bugfix specs, Requirements-First vs Design-First, Quick Spec; greenfield vs brownfield

### Takeaway
As of December 2026 there are four variants:
- Feature Spec, Requirements-First (the original, July 2025);
- Feature Spec, Design-First, with High or Low Level Design;
- Bugfix Spec, with `bugfix.md` holding Current, Expected and Unchanged behaviour, plus property tests;
- Quick Spec, which writes all three files in one pass with **no gates**.

Brownfield support is through steering generated from the codebase, design that analyzes the codebase, importing existing requirement documents, and Sync Files to mark existing work complete.

### Cited Findings
- **Feature Spec variants.** Requirements-First is "when you know the desired system behavior and the architecture is flexible". Design-First is for when "you have an architecture in mind, face strict non-functional requirements, are porting design documents, or need to check technical feasibility first." A default can be set in settings. — [Kiro docs: Feature Specs](https://kiro.dev/docs/specs/feature-specs/)
- **Design-First flow:** choose the detail level → `design.md` (components, data flow, tech stack, API contracts, non-functional considerations) → approve → derive requirements (user stories, EARS behaviours, edge cases) → approve → tasks → implementation. — [Kiro docs: Design-First](https://kiro.dev/docs/specs/feature-specs/tech-design-first/)
- **Bugfix Spec, `bugfix.md` sections:**
  - **Current Behavior (Defect):** "WHEN [condition] THEN the system [incorrect behavior]";
  - **Expected Behavior (Correct):** "WHEN [condition] THEN the system SHALL [correct behavior]";
  - **Unchanged Behavior (Regression Prevention):** "WHEN [condition] THEN the system SHALL CONTINUE TO [existing behavior]".

  — [Kiro docs: Bugfix Specs](https://kiro.dev/docs/specs/bugfix-specs/)
- **Bugfix design and tasks.** `design.md` holds the root cause analysis, the proposed fix, and three groups of properties to test (the current code shows the bug, the fixed code behaves correctly, unchanged behaviour still works). Tasks are generated with property-based tests that show the bug is reproducible, the bug is fixed, and nothing regressed. To start one, describe the bug with reproduction steps, expected behaviour and code that must not change. — [Kiro docs: Bugfix Specs](https://kiro.dev/docs/specs/bugfix-specs/)
- **Quick Spec.** Kiro asks clarifying questions up front (scope, constraints, edge cases), then generates all three files "in sequence, with no approval gates between phases." It is meant for well-understood features or rapid prototyping. For compliance-sensitive work the docs recommend a standard Feature Spec. "Vibe" mode, by contrast, saves no artifacts. — [Kiro docs: Quick Spec](https://kiro.dev/docs/specs/quick-spec/)
- **Brownfield:** import requirements via MCP (for example JIRA or Confluence) or by referencing a file in the repo ("`#foo-prfaq.md Generate a spec from it`"). Design-First can turn uploaded diagrams (PNG, JPG) into `design.md`. Kiro can scan the codebase to mark tasks complete. — [Kiro docs: Best Practices](https://kiro.dev/docs/specs/best-practices/)
- **Granularity:** "creating multiple specs for different features for your project rather than attempting to just have a single one for your entire codebase." Specs are kept in the repo next to the code. For cross-team specs, use a central specs repository linked via submodules, packages or symlinks. — [Kiro docs: Best Practices](https://kiro.dev/docs/specs/best-practices/)
- **Design grounded in the codebase:** Kiro "analyzes the codebase and approved requirements" when it writes the design. — [Introducing Kiro](https://kiro.dev/blog/introducing-kiro/)

### Inferences
- Quick Spec is Kiro's own answer to the "overkill" critique (Q7). For a benchmark, the gated Requirements-First Feature Spec is the canonical variant. Quick Spec is the natural "headless, no gate" variant.
- I found no greenfield-specific mode. Greenfield work simply starts with generated steering and Requirements-First.

### Gaps
- The first-release dates of Bugfix Specs, Design-First, Quick Spec and Analyze Requirements were not found. The kiro.dev changelog page only shows the latest CLI entries (December 2026), and I did not read the 2025–early-2026 blog archive pages. All I can say is that they shipped after GA (November 2025): the GA post lists only optional tasks and PBT as spec changes.

## Q6. Current version and state (December 2026); changes since the July 2025 launch

### Takeaway
Timeline:
- **2025-07-14:** preview launch with Requirements → Design → Tasks, steering and hooks.
- **2025-11-17:** GA, adding PBT, checkpoints, the CLI and optional tasks.
- **Through 2026:** Bugfix Specs, Design-First, Quick Spec, Analyze Requirements, Review comments, parallel wave execution, and specs on CLI, Web and Mobile were added. Kiro also expanded into workflows, Kiro Crew, memory, cloud sessions and "Approve for me".

The core three-file spec method itself is unchanged.

### Cited Findings
- **Launch, 2025-07-14** (Nikhil Swaminathan, Deepak Singh): specs, hooks and steering. — [Introducing Kiro](https://kiro.dev/blog/introducing-kiro/)
- **GA, 2025-11-17:**
  - PBT, checkpointing, multi-root workspaces;
  - Kiro CLI (spec creation in the CLI "coming shortly"; existing specs work);
  - organization plans via IAM Identity Center;
  - spec changes since preview: optional tasks, PBT, CLI access to specs, global steering, remote MCP.

  — [Kiro GA blog](https://kiro.dev/blog/general-availability/)
- **Platform support (December 2026).** Feature Specs, Bugfix Specs, Quick Spec and parallel task execution are on IDE, CLI, Web and Mobile. Analyze Requirements is IDE and CLI only. Correctness (PBT) is IDE only. — [Kiro docs: Specs](https://kiro.dev/docs/specs/)
- **2026 releases relevant to the method:**
  - Kiro CLI V3 became the default (2026-10-09);
  - "Kiro workflows" (2026-09-30): JSON/YAML "recipes" for multi-step agent graphs with review loops capped at 3 iterations. A bundled `feature-pipeline` covers requirements → design and review → plan → code → parallel code reviews → validation against requirements. Each step runs with fresh context;
  - "Spec it safe" security hardening (2026-10-30);
  - "Approve for me" (2026-11-10);
  - memory in IDE and CLI (2026-10-20);
  - Kiro for VS Code (2026-11-20).

  — [Kiro blog index](https://kiro.dev/blog/), [Introducing Kiro workflows](https://kiro.dev/blog/introducing-workflows/)
- **Version detail:** the Analyze Requirements docs mention Kiro IDE 1.4.215 or later. — [Kiro docs: Analyze Requirements](https://kiro.dev/docs/specs/analyze-requirements/). The latest changelog entries are CLI 3.9.0–3.10.1 (December 7–9, 2026). — [Kiro changelog](https://kiro.dev/changelog/)

### Inferences
- Kiro workflows' `feature-pipeline` is an agent-orchestrated version of the spec method with automated reviewer gates instead of human gates. That is relevant if the benchmark wants an "autonomous Kiro" variant. It is a separate feature, not part of Specs.

### Gaps
- I could not find the exact release dates of Bugfix Specs, Design-First, Quick Spec or wave execution (see Q5 Gaps).

## Q7. Limitations, critiques and evidence of effectiveness

### Takeaway
The main documented critique is that the method is heavy and verbose for small changes. Böckeler's example: a small bug became 4 user stories and 16 acceptance criteria. Others: reviewing markdown is a burden, one rigid workflow has to fit all problem sizes, and specs are used spec-first rather than maintained over time. Kiro's own docs admit PBT is evidence, not proof. I found **no published controlled evidence** that Kiro specs improve outcomes. Official posts are qualitative.

### Cited Findings
- **Overkill and verbosity.** The workflow was "like using a sledgehammer to crack a nut" for a small bug, which Kiro expanded into 4 user stories and 16 acceptance criteria, including "handle edge cases gracefully…". It was "way too verbose for the small bug I was asking it to fix". Kiro is easier to review than spec-kit because it has only three files, but she would "rather review code" than these documents. It is unclear how a single opinionated workflow suits the full range of problem sizes. (She tested Kiro in September 2025.) — [Böckeler, 2025-10-15](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- Böckeler's "false sense of control" critique (agents ignoring specs) is illustrated with spec-kit, **not** Kiro. — [Böckeler](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- **Kiro's own caveats.** PBT "provides evidence of correctness, not proof", weak properties can pass, and non-deterministic or external dependencies need mocks. — [Kiro docs: Correctness](https://kiro.dev/docs/specs/correctness/). Quick Spec is recommended against for compliance-sensitive work. — [Kiro docs: Quick Spec](https://kiro.dev/docs/specs/quick-spec/)
- **No quantitative evidence:**
  - the GA post reports no user counts or outcome metrics ("strong adoption of Specs") — [Kiro GA blog](https://kiro.dev/blog/general-availability/);
  - the PBT post makes only qualitative claims — [Kiro PBT blog](https://kiro.dev/blog/property-based-testing/);
  - the security-hardening post says it is a "research prototype and hypothesis" with no measured outcomes — [Spec it safe](https://kiro.dev/blog/spec-it-safe/).
- Kiro published "Benchmarking coding agents on the work developers bring to Kiro" (KiroBench, 2026-11-25). — [Kiro blog index](https://kiro.dev/blog/). I did not read it and cannot say whether it measures specs vs. no specs.

### Inferences
- Kiro's later product changes respond directly to the critiques: Quick Spec addresses gate overhead, Bugfix Specs address forcing user stories onto bugs, and Analyze Requirements addresses ambiguity. The benchmark should test whether the gated variant's overhead pays off on tasks of different sizes.

### Gaps
- No peer-reviewed or independent quantitative study of Kiro specs was found in this session.
- The KiroBench post was not read.

## Q8. Can the workflow be reproduced with another agent (e.g. Claude Code)? Published prompts and templates

### Takeaway
Yes. The method is just markdown files plus prompts and gates, and several public reproductions exist:
- community-extracted copies of Kiro's spec-agent system prompt on GitHub gists and system-prompt collections (unofficial, not verified against shipped code);
- **cc-sdd**, an MIT-licensed, Kiro-inspired harness for Claude Code and other agents (about 3.8k stars, v3.0) that claims Kiro spec compatibility.

The PBT verification, Analyze Requirements and wave execution depend on the Kiro product and can only be imitated with prompts.

### Cited Findings
- **The "Kiro Spec Agent System Prompt" gist (user notdp)** contains the full phase rules, the userInput gate strings, the design sections, the tasks format and the execution rules quoted in Q1–Q4. Its provenance is not officially confirmed. — [Gist (notdp)](https://gist.github.com/notdp/19822831b54190bd9c6b34f6b69fadeb)
- **Other copies.** Other gists adapt the same Spec Agent prompt for Claude Code ([gist oawang](https://gist.github.com/oawang/583b5e132c9d722099fbd15a8c196d7a), [gist CypherpunkSamurai](https://gist.github.com/CypherpunkSamurai/ad7be9c3ea07cf4fe55053323012ab4d); search-result evidence only, not opened). A Glama mirror hosts `prompts/Kiro/Spec_Prompt.txt` ([Glama](https://glama.ai/mcp/servers/@JamesANZ/system-prompts-mcp-server/blob/404ce4c27a251680432b073a7eb9ac660a206329/prompts/Kiro/Spec_Prompt.txt)). An aggregator lists Kiro prompts named "Spec Requirement Clarification", "Spec Task Execution" and "System Prompt" ([elifuzz awesome-system-prompts](https://elifuzz.github.io/awesome-system-prompts/kiro)). All of these are unofficial.
- **cc-sdd.** Installed with `npx cc-sdd@latest` and described as "Kiro-inspired". Its v3.0 skills are:
  - `kiro-discovery`, `kiro-spec-init`, `kiro-spec-requirements`, `kiro-spec-design`, `kiro-spec-tasks`;
  - `kiro-impl`, `kiro-spec-batch`;
  - `kiro-validate-gap`, `kiro-steering`.

  Templates and rules live in `{{KIRO_DIR}}/settings/`. The README says "Existing Kiro specs remain compatible and portable" and describes human phase gates. It is not an official Kiro product. — [github.com/gotalab/cc-sdd](https://github.com/gotalab/cc-sdd)
- **Steering is now portable.** Kiro reads AGENTS.md as always-included steering. — [Kiro docs: Steering](https://kiro.dev/docs/steering/)

### Inferences
- These parts can be reproduced from text alone: the three-file artifacts, the EARS format, the section templates, the `_Requirements:_` traceability, the three human gates, one-task-at-a-time execution, Bugfix Spec structure, and Quick Spec.
- These parts cannot be reproduced faithfully without Kiro: the Review comment UI, the Sync Files button (replace it with a prompt), hover-linked PBT with built-in shrinking (replace it with a PBT library plus a prompt), Analyze Requirements' heavy cross-requirement reasoning (replace it with a prompt), and parallel waves (replace them with sequential execution or subagents).

### Gaps
- I did not compare the gist text against Kiro's current shipping prompts. It may reflect the 2025 version: the gist does not mention Bugfix, Design-First or PBT.

## Template packaging notes

Goal: reproduce the Kiro Feature Spec (Requirements-First) workflow with headless Claude Code, staying faithful to the documented method. Each item says whether it comes from official docs (O) or from the unofficial prompt / independent observation (U).

### Files to ship in the template repo

1. **`CLAUDE.md`** (or `AGENTS.md`, which Kiro also reads). It contains:
   - the workflow summary;
   - imports of the steering files (`@.kiro/steering/product.md`, `@.kiro/steering/tech.md`, `@.kiro/steering/structure.md`), standing in for Kiro's `inclusion: always` (O);
   - the rule "work in `.kiro/specs/<kebab-feature>/`" (O: folder; U: kebab-case);
   - the phase-order and gate rules below.
2. **Steering files `.kiro/steering/`:**
   - `product.md`: purpose, users, key features, business objectives;
   - `tech.md`: frameworks, libraries, tools, constraints;
   - `structure.md`: layout, naming, imports, architecture.

   Ship them as skeletons with these headings (O), plus a "generate steering" prompt for brownfield repos (O: "Generate Steering Docs").
3. **Spec templates** (`.kiro/templates/` or embedded in the prompts):
   - `requirements.md` (U structure, O content):
     ```
     # Requirements Document
     ## Introduction
     <feature summary>
     ## Requirements
     ### Requirement 1
     **User Story:** As a <role>, I want <feature>, so that <benefit>
     #### Acceptance Criteria
     1. WHEN <event> THEN THE SYSTEM SHALL <response>
     2. IF <unwanted condition> THEN THE SYSTEM SHALL <response>
     3. WHILE <state> THE SYSTEM SHALL <response>
     ```
     EARS keywords allowed (O, Mavin): WHEN, WHILE, WHERE, IF…THEN, ubiquitous "THE SYSTEM SHALL", and complex combinations. Include edge cases (O).
   - `design.md` sections (U, close to O): Overview · Architecture (Mermaid diagram) · Components and Interfaces · Data Models · Error Handling · Testing Strategy. Optional: "Correctness Properties", where each property is a "For any … " statement citing the acceptance criteria it checks (O concept, U placement). Research is summarized inline with sources and no separate research files (U).
   - `tasks.md` (U):
     ```
     # Implementation Plan
     - [ ] 1. <coding objective>
       - <details>
       - _Requirements: 1.1, 1.2_
     - [ ] 2. <objective>
     - [ ] 2.1 <sub-task>
       - _Requirements: 2.3_
     - [ ]* 2.2 <optional task, e.g. property test>   (optional marker: syntax not officially documented)
     ```
     Rules: coding-only tasks, at most two levels, incremental and test-first, end with wiring and integration, no orphaned code (U). Dependencies and optional status are recorded (O).
   - Bugfix variant `bugfix.md` (O), with sections "Current Behavior (Defect)", "Expected Behavior (Correct)" and "Unchanged Behavior (Regression Prevention)" and the WHEN/THEN/SHALL/SHALL CONTINUE TO forms. Its `design.md` has Root Cause Analysis, Fix Approach, and Properties to test (bug exists / fix works / unchanged still works).
4. **Prompts.** Claude Code slash commands (`.claude/commands/*.md`) or skills, one per phase:
   - `spec-requirements <idea>`: write `requirements.md` from the rough idea without asking questions first and without exploring the code (U). Then output the gate question "Do the requirements look good? If so, we can move on to the design." and STOP.
   - `analyze-requirements` (optional, O): cross-requirement check for inconsistency, ambiguity, conflicting functional and non-functional constraints, unstated assumptions, and missing edge cases. Output questions that cite requirement IDs and suggest fixes, then update `requirements.md` once answers arrive.
   - `spec-design`: read the approved requirements, the steering files and the codebase (O). Write `design.md`. Gate question "Does the design look good? If so, we can move on to the implementation plan." STOP.
   - `spec-tasks`: write `tasks.md` from the design. Gate question "Do the tasks look good?" STOP.
   - `spec-execute [task-id]`: read all three files; do exactly one task (sub-tasks first); verify it against the referenced requirements; tick the checkbox; STOP for review. With no ID, recommend the next task (U). An optional "run all" mode executes in dependency order (O: waves; sequential in Claude Code unless subagents are used).
   - `spec-sync`: after an upstream edit, update downstream files in order (requirements → design → tasks), add tasks for new criteria, and mark tasks already done in the code (O: the Sync Files behaviour).
   - `quick-spec <idea>`: ask clarifying questions once (scope, constraints, edge cases), then write all three files with no gates (O).
   - `bugfix-spec <bug>`: produce `bugfix.md` → `design.md` → `tasks.md`, with property or regression tests (O).
5. **Optional hooks** (`.claude/settings.json`), mirroring Kiro hooks (O concept). Examples: a PostToolUse lint or test run on file write; a Stop hook that runs the test suite or a traceability checker.
6. **Optional checker script** (benchmark-side, not Kiro): parse `requirements.md` and `tasks.md`, and fail if any acceptance criterion ID is not cited by any task, or if any box is still unticked at the end.

### Where the human gates occur (standard Feature Spec, Requirements-First)
- **G1:** after `requirements.md`. The user approves or requests changes, and the loop repeats until explicit approval (O, plus U exact wording).
- **G1a (optional):** Analyze Requirements questions are answered by the human (O).
- **G2:** after `design.md`, a feasibility review (O).
- **G3:** after `tasks.md`. The human reviews the breakdown, adjusts priorities and marks optional tasks (O).
- **G4 (per task):** after each executed task, the human reviews the diff before the next task (O: per-task review and diffs; U: "stop, don't proceed automatically"). In "run all" mode G4 collapses into a single end review.
- **Design-First:** G1 = design (choosing High or Low Level first), G2 = derived requirements, G3 = tasks (O).
- **Quick Spec:** no gates between phases; there are clarifying questions up front and a review of the final task list (O).
- **Bugfix Spec:** same three phases as Feature Spec (O). The docs do not spell out its gates explicitly; assume the same gates.

### Headless execution notes for the benchmark
- In headless `claude -p` runs, every gate is a run boundary. Either inject a scripted "approved" reply (to measure an idealized pipeline), or have a simulated or real reviewer respond. Record the number of revision rounds per gate as a metric.
- Quick Spec is the natural "no-gate" control variant, and it is officially part of Kiro, so it is not a distortion of the method.
- Things to state explicitly as not reproduced: the IDE-only PBT with hover-linked traceability and shrinking UI; the Review comment UI; the Sync Files button; parallel waves; the heavy reasoning in Analyze Requirements. All of these are imitated by prompts and external libraries (for example Hypothesis or fast-check for PBT).
- Prefer citing official docs for each template element. Label elements taken from the unofficial prompt gist (design section names, the `_Requirements:_` syntax, the gate wording, coding-only tasks, one-task-then-stop) as "community-documented, unverified against current Kiro" in the template README.
