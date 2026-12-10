# DeepLearning.AI "Spec-Driven Development with Coding Agents" (JetBrains): the course methodology and the local SDD template

Research date: 2026-12-10. Abbreviations used below:
- **Course repo** = https://github.com/https-deeplearning-ai/sc-spec-driven-development-files (official companion repo).
- **Course page** = https://www.deeplearning.ai/short-courses/spec-driven-development-with-coding-agents/
- **Learn page** = https://learn.deeplearning.ai/courses/spec-driven-development-with-coding-agents
- **Template** = the local repo `C:/Users/borch/Projects/SDD` (files cited by path).

Raw course files quoted below were read from `https://raw.githubusercontent.com/https-deeplearning-ai/sc-spec-driven-development-files/main/<path>`.

Method and limits: the video transcripts are not public. The course's concepts come from the course page, the learn page's introduction text and secondary summaries. Its operational method comes from the course repo: the verbatim prompts for each lesson, the two skills, and snapshots of the AgentClinic project at the start of each video. Anything known only from the videos is marked **unverified**.

---

## 1. Who teaches the course, when was it released, and what are its lessons?

### Takeaway
The course is a beginner DeepLearning.AI short course built with JetBrains and taught by Paul Everitt (JetBrains developer advocate). It came out in mid-April 2026 and has about 15 video lessons of 1–6 minutes each, plus one reading and two quizzes. It uses one running example, "AgentClinic" (a TypeScript/Hono/SQLite web app), built with Claude Code in WebStorm.

### Cited Findings
- Instructor: Paul Everitt, Developer Advocate at JetBrains. Partner company: JetBrains. — [Course page](https://www.deeplearning.ai/short-courses/spec-driven-development-with-coding-agents/); [Learn page](https://learn.deeplearning.ai/courses/spec-driven-development-with-coding-agents)
- Everitt's JetBrains title differs between secondary sources ("Developer Advocate", "AI Developer Advocate", "Head of Developer Advocacy"). The course page says "Developer Advocate". — [Course page](https://www.deeplearning.ai/short-courses/spec-driven-development-with-coding-agents/); the variants were reported in search-result summaries and were not checked individually (**unverified**).
- Level: Beginner. Format: 15 video lessons, 1 reading, 2 quizzes (1 graded, a PRO feature). Length: 1h 26m on the current page (which says "Updated Nov 13, 2026"). An older `/alpha/` listing says "1 Hour 16 Minutes". — [Course page](https://www.deeplearning.ai/short-courses/spec-driven-development-with-coding-agents/); [alpha listing](https://www.deeplearning.ai/alpha/short-courses/spec-driven-development-with-coding-agents)
- Release date: the course page shows no release date. A secondary news aggregator dates the announcement to 15 April 2026 — [blockchain.news](https://blockchain.news/ainews/spec-driven-development-for-coding-agents-latest-short-course-with-jetbrains-by-deeplearning-ai) (**unverified** against a DeepLearning.AI primary source). This fits the course repo's commit history: first commit 2026-04-13 ("Add course lesson folders, skills, example specs, and README"), prompts added 2026-04-16, folders renamed to `VideoNN_*` on 2026-04-20, README retitled on 2026-06-01 — [GitHub commits API for the course repo](https://api.github.com/repos/https-deeplearning-ai/sc-spec-driven-development-files/commits)
- Lesson list as shown on the course page: 1 Introduction (4m), 2 Why spec-driven development? (4m), 3 Workflow overview (3m), 4 Set up your environment (reading, 5m), 5 Setup (1m), 6 Creating the constitution (5m), 7 Feature specification (3m), 8 Feature implementation (1m), 9 Feature validation (4m), 10 Project replanning (6m), 11 The second feature phase (6m), 12 The MVP (3m), 13 Legacy support (4m), 14 Build your own workflow (6m), 15 Agent replaceability (3m), 16 Conclusion (1m), 17 Quiz (graded), 18 [Optional] Quiz. — [Course page](https://www.deeplearning.ai/short-courses/spec-driven-development-with-coding-agents/)
- Course-page learning outcomes: (a) why SDD "can produce better results than vibe coding" and how experienced developers use it "to stay in control of complex projects"; (b) how to "write a project constitution and feature specs that preserve context across agent sessions, improve intent fidelity, and reduce cognitive debt"; (c) how to "apply a repeatable plan-implement-verify workflow to new and existing codebases, then automate it with custom agent skills." — [Course page](https://www.deeplearning.ai/short-courses/spec-driven-development-with-coding-agents/)
- The course page lists no repo or notebook ("0 code examples"). The companion repo is public on GitHub, under the DeepLearning.AI organisation. — [Course page](https://www.deeplearning.ai/short-courses/spec-driven-development-with-coding-agents/); [Course repo](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files)
- Course tooling: Node.js v18+, Git, "a coding agent (the course uses Claude Code, but the workflow is agent-agnostic)", and an IDE ("the course uses WebStorm"). — [Course repo README](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files)
- The repo has one folder per video, each a snapshot of AgentClinic at the start of that video: `Video05_Creating_the_Constitution` (empty scaffold) through `Video14_Agents_replaceability` ("Feedback Form merged, feature-spec skill created, next feature spec drafted, backlog/ with research notes"). "Videos 2-4 … are conceptual and do not have starter code." — [Course repo README](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files)
- The repo also has `prompts/Lesson_04_prompts.md` … `Lesson_13_prompts.md` (verbatim prompts), `skills/` (`changelog` with a `scripts/changelog.py`, and `feature-spec`) and `example_specs/` (`AgentClinic-Mission.md`, `AgentClinic-Tech-Stack.md`). — [Course repo tree via GitHub API](https://api.github.com/repos/https-deeplearning-ai/sc-spec-driven-development-files/git/trees/main?recursive=1)

### Inferences
- The course uses three numbering schemes. Prompt files are numbered "Lesson 04" (constitution) to "Lesson 13" (agent replaceability). Video folders run from Video05 (constitution) to Video14 (agent replaceability). The course page puts "Creating the constitution" at item 6. The template's `prompts.md` uses the prompt-file numbering (e.g. "Constitution (course lesson 4)"). Lesson references should be cross-checked with this mapping: prompt Lesson N = video folder N+1 = course-page item N+2. For example, prompt Lesson 04 = Video05 = page item 6, "Creating the constitution".
- The demo specs are dated 2026-03-30 to 2026-04-07 (e.g. `specs/2026-03-30-hello-hono`, `specs/2026-04-07-about-us-content`), so the course was recorded a few weeks before release.

### Gaps
- No primary DeepLearning.AI or JetBrains announcement with an exact release date was found.
- Video transcripts were not available. The content of lessons 1–3 (conceptual) and lesson 15 (agent replaceability) is known only from the page blurbs and the prompt files.

---

## 2. What is the course's method (constitution, feature specs, workflow, replanning, changelog, skills)?

### Takeaway
The course method is a three-file project **constitution** (`specs/mission.md`, `specs/tech-stack.md`, `specs/roadmap.md` with "very small phases") plus, for each roadmap phase, a **feature branch** and a dated spec folder `specs/YYYY-MM-DD-feature-name/` with `plan.md` (numbered task groups), `requirements.md` (scope, decisions, context) and `validation.md` (how to know it succeeded and can be merged). The agent always interviews the human (forced `AskUserQuestion`) before writing any spec. The human then reviews the spec, the agent implements the task groups, and validation and review follow. Then come a `CHANGELOG.md` update and a merge. Replanning between phases adjusts the constitution and the roadmap. Repeated prompts become agent skills (`changelog`, `feature-spec`). The same loop is applied to a legacy codebase by deriving the constitution from the code. The prompts are short and conversational. The course has no requirement IDs, traceability matrix or formal approval states.

### Cited Findings
**Concept framing (course/learn pages)**
- "Spec-Driven Development involves developing a constitution at the project level to define the immutable standards." Greenfield constitutions are developed in conversation. In brownfield, "you'll generate the project constitution based on the existing code base." — [Learn page](https://learn.deeplearning.ai/courses/spec-driven-development-with-coding-agents)
- "These loops isolate each feature on its own branch with plan, implement, and verify steps." — [Learn page](https://learn.deeplearning.ai/courses/spec-driven-development-with-coding-agents)
- "You define the problem, success criteria, constraints, and so on, and the agent can elaborate to create a fuller plan." — [Learn page](https://learn.deeplearning.ai/courses/spec-driven-development-with-coding-agents)

**Constitution (prompt Lesson 04 / Video05)**
- Prompt 1 sets the project and points to stakeholder input: "We are writing AgentClinic, a place for AI agents to get relief from their humans. Look in the README.md for input from stakeholders." — [Lesson_04_prompts.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/prompts/Lesson_04_prompts.md)
- Prompt 2: "create a 'constitution' in a specs directory: `mission.md`, `tech-stack.md`, `roadmap.md` for high-level implementation order, in very small phases of work. Important: You *must* use your AskUserQuestion tool, grouped on these 3, before writing to disk." — same source
- Refinement prompts, one change each: "Use server-side TypeScript and recommend a framework."; "Add a target audience to the mission: …"; "In tech stack add that we use SQLite." — same source
- Sample constitution content in the demo: mission.md covers Purpose, Primary Audience, Stakeholder Voices and What Success Looks Like. tech-stack.md covers language/runtime, backend, frontend, DB, testing, tooling and "Gaps / Future Considerations". roadmap.md says "Phases are intentionally small — each should be implementable in one focused session" and lists phases as checkbox lists with a Goal line. — `Video14_Agents_replaceability/specs/{mission,tech-stack,roadmap}.md` in the [Course repo](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files)

**Feature specification (prompt Lesson 05 / Video06)**
- "Find the next phase on specs/roadmap.md and make a branch, ask me about the feature spec. Create: A new directory YYYY-MM-DD-feature-name under specs … `plan.md` as a series of numbered task groups. `requirements.md` for the scope, decisions, context. `validation.md` for how to know the implementation succeeded and can be merged. Refer to specs/mission.md and specs/tech-stack.md for guidance. Important: You *must* use your AskUserQuestion tool, grouped on these 3, before writing to disk." — [Lesson_05_prompts.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/prompts/Lesson_05_prompts.md)
- The human edits the spec through the agent before coding, keeping the three files in sync: "Add a task group to the plan to have a minimal AgentClinic home page and update the rest of the feature spec to be in sync." — same source
- Demo spec (`2026-04-07-about-us-content`). requirements.md has Scope (content table, page structure, navigation), Decisions, and Context (tone guidance, "Stack pointers" to existing files to imitate, "Out of scope"). plan.md has groups (Page Component, Route, Navigation, Tests) whose numbered tasks name real files. validation.md has Automated Tests (`npm test`, `npm run typecheck` exit 0, plus specific assertions), Manual Checks, a Tone Check and a "Definition of Done". The demo has no requirement IDs, and tests come last (Group 4). — `Video14_Agents_replaceability/specs/2026-04-07-about-us-content/*.md` in the [Course repo](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files)

**Implementation (prompt Lesson 06 / Video07)**
- The whole implementation prompt is "Implement the remaining task groups." — [Lesson_06_prompts.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/prompts/Lesson_06_prompts.md)

**Validation, mid-feature change and merge (prompt Lesson 07 / Video08)**
- Change code and spec together: "Update specs/2026-03-30-hello-hono/plan.md and implementation of a main layout component …". Back-fill the spec after a decision: "Update the spec to capture that the header, footer, and main components should be in their own files." — [Lesson_07_prompts.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/prompts/Lesson_07_prompts.md)
- Close the phase: "Mark this specs/roadmap.md phase as complete, commit this work, switch to main, and merge this branch, then delete it." So **the agent merges**. — same source

**Replanning and changelog (prompt Lesson 08 / Video09)**
- Add project-wide rules to the constitution and propagate them: "Update this tech-stack.md to capture that we want to use Vitest tests for validation …"; "Update existing specs and code to reflect these testing changes."; "Write a new test suite using the specified testing framework."; "The product's web UI should follow responsive design. Update the product specs and all feature specs to reflect this, as well as any code." — [Lesson_08_prompts.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/prompts/Lesson_08_prompts.md)
- Create the changelog skill: "I want to keep a CHANGELOG.md in the project root, with headings for dates. If no changelog, examine git commits and add bullets for each date. Then, as we work, we will manually invoke this skill before merging. Help me write a skill for this." Then "Use your changelog skill …", then merge. Roadmap restructure: "Go to the roadmap.md and combine phases 2-3-4-5 into a new phase 2." — same source
- So testing (Vitest) is **added at replanning, after the first feature**. It was not there from the start. — inferred from the prompt order above and the Video10 snapshot, which adds `tests/` and `vitest.config.ts` ([Course repo tree](https://api.github.com/repos/https-deeplearning-ai/sc-spec-driven-development-files/git/trees/main?recursive=1))

**Second feature phase (prompt Lesson 09 / Video10)**
- Steering ("Our brand colors are orange and black."; "Use extracted props definitions with a TypeScript type …"). Multi-agent review: "Do a deep review: Spawn multiple subagents to go through all the changes on this branch from three different perspectives and see if anything doesn't make sense, could be better, etc." Then the changelog skill. — [Lesson_09_prompts.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/prompts/Lesson_09_prompts.md)

**MVP (prompt Lesson 10 / Video11)**
- One larger spec covering all remaining roadmap features ("Go through all the features on specs/roadmap.md, make a mvp branch, and ask me about the feature specs needed to complete an MVP"), then "Implement this plan." Afterwards: "Based on the MVP, did you find anything that needs clarification in the specs?" — [Lesson_10_prompts.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/prompts/Lesson_10_prompts.md)

**Legacy support (prompt Lesson 11 / Video12)**
- "We have an AgentClinic project … Make a constitution in a specs directory … `roadmap.md` should be based on the TODO.md … in very small phases of work. Interview me about mission, target audience, tech stack gaps." (AskUserQuestion forced.) — [Lesson_11_prompts.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/prompts/Lesson_11_prompts.md)

**Build your own workflow / skills (prompt Lesson 12 / Video13)**
- "I want to stop repeating the feature spec prompt. Use your skill creator to help me write a 'feature spec' local skill." Then "Use your feature-spec skill to work on the next roadmap feature." — [Lesson_12_prompts.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/prompts/Lesson_12_prompts.md)
- The course `feature-spec` skill: find the next phase (the "first section whose items are all `[ ]`"); `git checkout -b phase-N-<kebab-name>`; interview with "exactly **3 questions in one call**" (Scope / Decisions / Context); "Do **not** write any files until the user has answered all three questions"; read mission/tech-stack; write the three files. Constraints: "no new dependencies without user approval", follow existing conventions, keep scope "focused and independently shippable". — [skills/feature-spec/SKILL.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/skills/feature-spec/SKILL.md)
- The course `changelog` skill runs `scripts/changelog.py`. With no CHANGELOG.md it writes the full history grouped by date. Otherwise it prepends commits newer than the newest `## YYYY-MM-DD` heading, "Each commit is one bullet", and it is idempotent. — [skills/changelog/SKILL.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/skills/changelog/SKILL.md)
- The demo `CHANGELOG.md` is a plain list of commit subjects under dates (including a duplicated bullet). — `Video14_Agents_replaceability/CHANGELOG.md` in the [Course repo](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files)
- A `backlog/` folder with a dated research note (`backlog/2026-04-07-vercel-database-options.md`: Context, ranked options, Recommendation) appears in the Video14 snapshot. — [Course repo](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files)

**Agent replaceability (prompt Lesson 13 / Video14)**
- The only prompt is "What parts of our code need more tests?" — [Lesson_13_prompts.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/prompts/Lesson_13_prompts.md). The idea that this prompt is run in a different agent to show that specs make agents interchangeable is **unverified** (no transcript). It is suggested by the lesson title and by the secondary summary "Keep the workflow agent-agnostic so the underlying tool can be swapped" — [beri.net notes](https://www.beri.net/learning/dlai-spec-driven-development-coding-agents) (secondary).

### Inferences
- In operational terms, the course loop is: constitution (interview, then draft, then one-line refinements) → per phase: branch + interview + 3-file spec → human edits the spec through prompts → "implement the remaining task groups" → steer, test, review (optionally with subagents) → back-fill the spec with decisions → changelog → mark the roadmap phase complete → merge → replan (constitution rules, roadmap restructure, "anything needing clarification?").
- Validation in the course is a checklist definition of done (commands exit 0, specific assertions, manual and tone checks), not a requirement-traceability matrix.
- The course's discipline lives mainly in prompts and two skills. There is no AGENTS.md/CLAUDE.md "boundaries" file in the snapshots listed by the tree. The Video14 snapshot has `.claude/skills/feature-spec/SKILL.md`, so skills are installed in Claude Code's own directory. — [Course repo tree](https://api.github.com/repos/https-deeplearning-ai/sc-spec-driven-development-files/git/trees/main?recursive=1)

### Gaps
- What the videos say about when and how the human reviews the plan before "Implement the remaining task groups" (verbal guidance only, **unverified**).
- Whether the course explicitly recommends test-first anywhere: no prompt or skill in the repo asks for it.
- The contents of `example_specs/AgentClinic-Mission.md` and `-Tech-Stack.md` were not read in full.

---

## 3. Which principles does the course emphasise?

### Takeaway
The stated principles are: specs over vibe coding (intent fidelity), persistent context against "context decay" because agents are stateless, very small phases, the human in control through interviews and spec review, keeping spec and code in sync (update the spec when decisions change), replanning as a normal step, reusable skills, and agent-agnosticism. Test-first and formal approval gates are **not** part of the course as evidenced by the repo.

### Cited Findings
- Better results than vibe coding; staying "in control of complex projects". — [Course page](https://www.deeplearning.ai/short-courses/spec-driven-development-with-coding-agents/)
- Specs "preserve context across agent sessions, improve intent fidelity, and reduce cognitive debt." — [Course page](https://www.deeplearning.ai/short-courses/spec-driven-development-with-coding-agents/)
- "specs help eliminate context decay between sessions, preserving the non-negotiable." "Agents are stateless, so loading them with the highest quality context right when they boot up is important." — [Learn page](https://learn.deeplearning.ai/courses/spec-driven-development-with-coding-agents)
- "Spec-Driven Development is currently the best type of workflow for building serious applications." Without a spec, the agent makes key architectural decisions by default (paraphrase on the page). "Lazy prompting" is endorsed when one prompt is enough. — [Learn page](https://learn.deeplearning.ai/courses/spec-driven-development-with-coding-agents)
- Small increments: "very small phases of work" (prompts for Lessons 04 and 11); "Phases are intentionally small — each should be implementable in one focused session" (demo roadmap). — [Lesson_04_prompts.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/prompts/Lesson_04_prompts.md); `Video14_Agents_replaceability/specs/roadmap.md`
- Interview the human before writing: AskUserQuestion "*must*" be used "before writing to disk" (Lessons 04, 05, 10, 11, 12). — [prompts folder](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/tree/main/prompts)
- Spec and code kept in sync: "update the rest of the feature spec to be in sync"; "Update the spec to capture …"; "Update existing specs and code …". — Lessons 05, 07 and 08 prompts
- Replanning is deliberate, and the workflow is agent-agnostic. — [beri.net notes](https://www.beri.net/learning/dlai-spec-driven-development-coding-agents) (secondary). Agent-agnostic is also stated in the [Course repo README](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files) ("the workflow is agent-agnostic").
- A secondary page says the course "draws on GitHub's open-source spec-kit, which popularized the constitution-then-specification pattern". — [beri.net notes](https://www.beri.net/learning/dlai-spec-driven-development-coding-agents) (**unverified**, secondary)

### Inferences
- In the course, "Test-first" is really "tests as validation". Tests are written as the last plan group (demo About-Us plan) or added retroactively at replanning (Lesson 08).
- Human approval is conversational (interview answers, then edit prompts), not a recorded status.

### Gaps
- No transcript to confirm how strongly the videos stress "cognitive debt" and the human-review step.

---

## 4. The local template: workflow, artifacts, IDs, gates and boundaries

### Takeaway
The template (`C:/Users/borch/Projects/SDD`) is an OpenCode-oriented packaging of the course method. It keeps the constitution, the dated 3-file feature folder, the changelog skill, the feature-spec skill and the backlog. It adds formal **requirement IDs** (US/R/NF/C), a **traceability coverage table** (V/M/A checks), a **clarify-spec** gate with draft→clarified→approved status, a **10-step agent workflow with two explicit approval gates**, **test-first** tests that must fail first, a "Boundaries — do NOT" list, a richer changelog (deviations, lessons, next), and a "specs point to code, never the reverse" rule.

### Cited Findings
**Entry point and artifacts**
- `AGENTS.md` maps the files: `specs/mission.md` (Why), `specs/tech-stack.md` (How), `specs/roadmap.md` (When), `CHANGELOG.md` (What shipped), `backlog/` (What might come). OpenCode auto-loads the first three through `opencode.json` (`"instructions": ["specs/mission.md","specs/tech-stack.md","specs/roadmap.md"]`). — `C:/Users/borch/Projects/SDD/AGENTS.md`; `C:/Users/borch/Projects/SDD/opencode.json`
- The constitution ships as a stub. "If `specs/mission.md` still starts with **TEMPLATE** … run the `constitution` skill before anything else." — `AGENTS.md`
- Feature folder: `specs/YYYY-MM-DD-<feature-name>/` with `requirements.md` (what, IDs R1…, NF1…), `plan.md` (how, numbered task groups) and `validation.md` (definition of done, checks V01… mapped to requirement IDs). — `AGENTS.md`
- `examples/recipe-box/` (FastAPI + SQLite) is a style reference only: "never build from them … never edit them." — `C:/Users/borch/Projects/SDD/examples/README.md`; `AGENTS.md`

**Feature workflow (AGENTS.md, 10 steps)**
1. Read the constitution and the latest CHANGELOG. 2. Find the **current** feature in the roadmap. 3. If `requirements.md` is not **approved**: run `clarify-spec`, then stop and wait. 4. Read requirements → plan → validation; put anything unclear under "Open questions" in `plan.md` and stop. 5. "Wait for the human to approve `plan.md`." 6. Create the branch, write tests from `validation.md` first (behaviour-named, with each test's name written next to its check), and confirm they fail. 7. Implement group by group, tick checkboxes, commit per group; update `plan.md` in the same commit if the code diverges; if it would diverge from `requirements.md`, "stop and ask first". 8. Run every check and report in the given format. 9. "When the human confirms", run the changelog skill and open the PR. 10. "Stop. Merging and replanning are done by the human." — `C:/Users/borch/Projects/SDD/AGENTS.md`

**Boundaries (AGENTS.md "do NOT")**
- No edits to mission/tech-stack/roadmap/requirements unless asked (skill-described edits count as asked). No coding before requirements and plan are approved. No undeclared dependency without asking. No editing committed migrations. Nothing outside the current spec. No deleting or weakening tests. No spec IDs/paths/phase names in code, comments, docstrings or test names. No commits to `main`, no merging PRs. No edits to existing CHANGELOG entries. — `AGENTS.md`

**Skills (`.agents/skills/`)**
- `constitution`: Mode A (new project) asks one batched interview (what/who, problem, out of scope, stack, MVP, hard rules), drafts the 3 files, lists "Assumptions to confirm" and stops. Mode B (existing code) explores first and documents what the code "actually does": "Known deviations", `(?)` guesses, a "Phase 0 — Current state" roadmap, and a changelog backfill. Quality bar: rules concrete enough to check in review, no aspirational rules, each file about 2 screens. — `C:/Users/borch/Projects/SDD/.agents/skills/constitution/SKILL.md`
- `feature-spec`: reads the constitution, CHANGELOG and the latest spec; branch `feature/YYYY-MM-DD-<name>`; one-message interview (goal, stories, out of scope, NFRs); templates with US/R/NF IDs and status **draft**; V/M/A checks where "Every R and NF ID must appear at least once"; plan built from real file paths, "Group 1 is setup; group 2 writes the tests (test-first)"; marks the roadmap row `current`; runs `clarify-spec` and stops. — `C:/Users/borch/Projects/SDD/.agents/skills/feature-spec/SKILL.md`
- `clarify-spec`: checklist covering IDs, testability, data, errors, edge cases, scope, non-functional and consistency. At most 7 questions with suggested defaults, written into a Clarifications table. "you do NOT answer your own questions". Answers that change requirements are applied only after the user agrees. Asks the user before setting **approved**. — `C:/Users/borch/Projects/SDD/.agents/skills/clarify-spec/SKILL.md`
- `changelog`: written by the agent from git log/diff plus the spec. Plain-language bullets, "Deviations from spec", "Lessons → constitution" (proposed, not applied) and "Next". Shown to the user and committed after approval. Never edits older entries; idempotent. — `C:/Users/borch/Projects/SDD/.agents/skills/changelog/SKILL.md`; template comment in `C:/Users/borch/Projects/SDD/CHANGELOG.md`
- `backlog/README.md`: one dated note per topic; "A note is input, not a plan: never implement from it directly"; notes are never updated (write a new dated note instead); note template = Context / Options / Recommendation. — `C:/Users/borch/Projects/SDD/backlog/README.md`

**IDs and traceability (example spec)**
- `requirements.md` status line "draft → clarified → approved". User stories US1–US5. A data table (types, limits, null vs missing). R1–R9 with exact status codes. NF1–NF5 that are measurable (e.g. "under 200 ms"). Out of scope. Clarifications C1–C2. — `C:/Users/borch/Projects/SDD/examples/recipe-box/specs/2026-10-13-recipe-crud/requirements.md`
- `validation.md`: V01–V21, each tagged with an R/NF/C ID and a behaviour-named test; a coverage table where every ID appears; commands that must pass; manual M01; architecture A01–A05; a 4-part report format (✅/❌ per check, coverage, command output, plan deviations). — `.../2026-10-13-recipe-crud/validation.md`
- `plan.md`: Approach; a Files table with a Requirements column; groups 1 Setup, 2 Tests first ("confirm they fail for the right reason"), 3 Data layer, 4 API, 5 Finish (lint, architecture, validation report, then changelog + PR "do not merge" after human confirmation); Decisions; Open questions ("add anything ambiguous here and stop instead of guessing"). — `.../2026-10-13-recipe-crud/plan.md`
- The example roadmap has a status table (current/planned/idea), an MVP definition, a parking lot and an 8-item "Replanning (after every feature)" checklist (changelog in PR, human merges, mark done/current, new tech-stack rules, mission still valid, update spec to reality, reorder, draft the next spec + clarify). — `C:/Users/borch/Projects/SDD/examples/recipe-box/specs/roadmap.md`

**Prompts and README**
- `prompts.md` follows the course's lesson order and adapts it for OpenCode. AskUserQuestion is replaced by "Ask me your questions first and wait for my answers before writing any file". It suggests using OpenCode's **Plan** agent for spec steps and **Build** for implementation. — `C:/Users/borch/Projects/SDD/prompts.md`
- The README loop: constitution → feature-spec → clarify-spec → approve requirements → approve plan → tests first → implement → validate → changelog + PR → replan. — `C:/Users/borch/Projects/SDD/README.md`

### Inferences
- The template turns the course's conversational loop into a gated process an agent can check for itself (status fields, coverage table, stop points). This makes it easier to benchmark, because every gate leaves a trace in a file.

### Gaps
- None for the local files. (`specs/mission.md`, `tech-stack.md` and `roadmap.md` were deliberately not read: they are this project's own constitution, not the method.)

---

## 5. Where does the template follow the course, and where does it add or change things?

### Takeaway
The template follows the course faithfully in its structure: the 3-file constitution, the dated 3-file feature folders, very small roadmap phases, interview-before-writing, the changelog and feature-spec skills, the backlog, the legacy mode, the multi-angle review and the agent-agnostic intent. Its main changes are formal IDs and traceability, a clarify gate, explicit approval states, test-first, a human-only merge, a boundaries list, a richer changelog, a no-spec-IDs-in-code rule, and OpenCode packaging.

### Cited Findings
**Faithful to the course**
| Element | Course | Template |
|---|---|---|
| Constitution = mission / tech-stack / roadmap in `specs/` | [Lesson_04_prompts.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/prompts/Lesson_04_prompts.md) | `AGENTS.md`, `constitution/SKILL.md` |
| "very small phases" | Lesson 04/11 prompts | `prompts.md` §1, `README.md` ("one branch, one spec folder, one merge") |
| `specs/YYYY-MM-DD-feature-name/` with plan/requirements/validation | [Lesson_05_prompts.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/prompts/Lesson_05_prompts.md) | `AGENTS.md`, `feature-spec/SKILL.md` |
| Plan as numbered task groups | Lesson 05 prompt | `feature-spec/SKILL.md` |
| Interview first, one batched message, no file writes before answers | Lessons 04/05/11/12 (AskUserQuestion forced) | `prompts.md` tips; `constitution` and `feature-spec` skills |
| Edit the spec before coding, keeping the 3 files in sync | Lesson 05 prompt 2 | `prompts.md` §2 "Change the spec before coding" |
| Change code and spec together; back-fill the spec | Lesson 07 prompts | `prompts.md` §5; `AGENTS.md` step 7 |
| Project-wide rule in tech-stack, propagated to specs and code | Lesson 08 prompts | `prompts.md` §6 |
| Changelog in the root, `## YYYY-MM-DD` headings newest first, backfill from git, invoked before merge, idempotent | [changelog SKILL.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/skills/changelog/SKILL.md) | `changelog/SKILL.md` |
| Combine roadmap phases at replanning; "anything that needs clarification?" | Lessons 08 and 10 | `prompts.md` §9 |
| Deep review from three perspectives with subagents | [Lesson_09_prompts.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/prompts/Lesson_09_prompts.md) | `prompts.md` §7 (names the angles: spec correctness, code quality vs tech-stack, tests/edge cases) |
| Legacy: constitution from the existing code, roadmap from TODO.md | [Lesson_11_prompts.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/prompts/Lesson_11_prompts.md) | `constitution` Mode B; `prompts.md` §10 |
| Turn a repeated prompt into a skill | [Lesson_12_prompts.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/prompts/Lesson_12_prompts.md) | `prompts.md` §11 |
| `backlog/` dated research notes (Context / Options / Recommendation) | `Video14_Agents_replaceability/backlog/2026-04-07-vercel-database-options.md` | `backlog/README.md` (same template shape) |
| Agent replaceability ("What parts of our code need more tests?") | [Lesson_13_prompts.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/prompts/Lesson_13_prompts.md) | `prompts.md` §12 (same prompt plus "with the requirement IDs"; "Try the same prompt in another agent") |
| No new dependencies without approval | course `feature-spec` SKILL.md Constraints | `AGENTS.md` boundaries |

**Additions and changes in the template**
1. **Requirement IDs and traceability.** The course's requirements.md is "scope, decisions, context" with no IDs (demo About-Us spec). The template uses US/R/NF/C IDs, V/M/A checks and a coverage table where every ID must appear. — Course: `Video14_.../specs/2026-04-07-about-us-content/requirements.md`; Template: `feature-spec/SKILL.md`, example `validation.md`
2. **Clarify step and status machine.** `clarify-spec` (≤7 questions, suggested defaults, Clarifications table) and requirements status draft→clarified→approved. `prompts.md` itself labels this "extra step, not in the course". — `C:/Users/borch/Projects/SDD/prompts.md` §3
3. **Two explicit approval gates** (requirements approved, plan approved) before any code; "Open questions" plus stop. The course goes from the interview and spec edits straight to "Implement the remaining task groups". — `AGENTS.md` steps 3–5; [Lesson_06_prompts.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/prompts/Lesson_06_prompts.md)
4. **Test-first.** The template's plan group 2 writes the tests, which must fail first. In the course, tests come last in the plan (demo About-Us Group 4) and the test framework is only added at replanning (Lesson 08). — `feature-spec/SKILL.md`; [Lesson_08_prompts.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/prompts/Lesson_08_prompts.md)
5. **The human merges.** The course has the agent "switch to main, and merge this branch, then delete it". The template forbids committing to main or merging, and the agent opens a PR. `prompts.md` notes: "(The course lets the agent merge and delete the branch itself. This repo's rule is that you merge.)" — [Lesson_07_prompts.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/prompts/Lesson_07_prompts.md); `prompts.md` §8
6. **Branch naming.** Course skill: `phase-N-<kebab-name>`. Template: `feature/YYYY-MM-DD-<name>`, matching the spec folder. The template README claims the date-based naming is the "same as the course", which holds for spec folders but not for the course skill's branch names. — [course feature-spec SKILL.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/skills/feature-spec/SKILL.md); `C:/Users/borch/Projects/SDD/README.md` "Conventions (same as the course)"
7. **Interview content.** Course: exactly 3 questions (Scope / Decisions / Context). Template: goal, user stories, out of scope, NFRs, "only what you cannot infer". — the two `feature-spec` skills
8. **Changelog.** Course: a Python script writes one bullet per commit subject. Template: agent-written plain-language bullets per feature, plus "Deviations from spec", "Lessons → constitution" (proposed) and "Next", approved by the human before commit; no script. — the two `changelog` skills
9. **Explicit validation report format** (✅/❌ per check, coverage table, commands, deviations). The course's validation.md ends with a prose "Definition of Done". — example `validation.md` vs course About-Us `validation.md`
10. **Boundaries list and AGENTS.md entry point.** The course snapshots have no AGENTS.md/CLAUDE.md (none appears in the repo tree). — [Course repo tree](https://api.github.com/repos/https-deeplearning-ai/sc-spec-driven-development-files/git/trees/main?recursive=1); `AGENTS.md`
11. **"Specs point to code, never the other way round".** No spec IDs in code or test names; tests are named after behaviour and mapped back in validation.md. This has its own clean-up prompts (`prompts.md` §13, "extra step, not in the course"). — `AGENTS.md`; `prompts.md`
12. **Roadmap format.** The course roadmap uses checkbox lists per phase (a phase is next when all its items are `[ ]`). The template uses status tables (current/planned/idea/done) with a spec-folder column, an MVP definition, a parking lot and an explicit replanning checklist. — course `Video14_.../specs/roadmap.md`; template `examples/recipe-box/specs/roadmap.md`
13. **Constitution skill.** The course writes the constitution from an ad-hoc prompt (no skill in `skills/`). The template packages it as a skill with greenfield/brownfield modes, "Known deviations", `(?)` markers and a "Phase 0 — Current state". — [Course repo tree](https://api.github.com/repos/https-deeplearning-ai/sc-spec-driven-development-files/git/trees/main?recursive=1); `constitution/SKILL.md`
14. **Agent and platform.** Course: Claude Code (`.claude/skills/`, AskUserQuestion, skill-creator) and WebStorm. Template: OpenCode (`.agents/skills/`, `opencode.json` auto-loading, Plan/Build agents). — [Course repo README](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files); `README.md`, `opencode.json`
15. **Stack-neutral example.** The template's example is FastAPI/Python. The course's is TypeScript/Hono/SQLite. — `examples/README.md`; course `tech-stack.md`
16. **CHANGELOG/backlog read at spec time.** The template's agent reads the latest CHANGELOG entries and backlog notes on the topic before drafting a spec. In the course, CHANGELOG is only written. — `AGENTS.md` step 1; `feature-spec/SKILL.md` step 1

### Inferences
- The template sits closer to a requirements-engineering style of SDD (traceable IDs, coverage, approval states) layered on the course's lightweight file layout. When benchmarking, it should be treated as "course method + gating/traceability extensions", not as the course verbatim.
- `prompts.md` cites "the author's original prompts" at `https://github.com/ed-an/agents/tree/main/prompts`. The official prompts found here are in the DeepLearning.AI course repo. The `ed-an/agents` link was not verified. — `C:/Users/borch/Projects/SDD/prompts.md`

### Gaps
- Not verified whether the videos verbally recommend a human merge, test-first or plan review (the repo prompts do not).

---

## 6. Where are the human gates, and which could be simulated?

### Takeaway
Course gates are conversational: interview answers, spec-edit prompts, steering during implementation, and replanning decisions. The agent merges. The template has 6–8 explicit gates recorded in files. For a benchmark, most of them can be simulated with a scripted "human" that answers interview and clarify questions from a fixed brief and auto-approves when the status checks pass. Merge and replanning judgement are the hardest to simulate faithfully.

### Cited Findings
**Course gates (from prompts)**
- G-C1 Constitution interview answers (AskUserQuestion), then one-line refinements. — [Lesson_04_prompts.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/prompts/Lesson_04_prompts.md)
- G-C2 Feature interview (Scope/Decisions/Context), then spec edits ("Add a task group …"). — [Lesson_05_prompts.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/prompts/Lesson_05_prompts.md)
- G-C3 The human decides to start implementing ("Implement the remaining task groups."). — [Lesson_06_prompts.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/prompts/Lesson_06_prompts.md)
- G-C4 Steering and review during and after implementation (layout change, brand colours, TypeScript props, deep review). — Lessons 07 and 09 prompts
- G-C5 The human orders the changelog, roadmap completion and merge (the agent executes the merge). — Lessons 07 and 08 prompts
- G-C6 Replanning: new tech-stack rules, combining phases, clarification review. — Lessons 08 and 10 prompts

**Template gates (from files)**
- G-T1 Constitution: interview answers, then review "Assumptions to confirm" (Mode A) or `(?)` items and "Known deviations" (Mode B). — `constitution/SKILL.md`
- G-T2 Feature-spec interview answers. — `feature-spec/SKILL.md` step 3
- G-T3 Clarify: answer ≤7 questions; agree to requirement edits; approve status → **approved**. — `clarify-spec/SKILL.md`
- G-T4 Plan approval (after any "Open questions" are resolved). — `AGENTS.md` steps 4–5
- G-T5 Mid-implementation: deviation from requirements → "stop and ask first"; a new dependency → ask. — `AGENTS.md` step 7 and boundaries
- G-T6 Validation report confirmation ("When the human confirms"). — `AGENTS.md` step 9
- G-T7 Changelog entry approval (and the decision on large deviations). — `changelog/SKILL.md` steps 6, 9
- G-T8 PR merge plus replanning checklist (human only). — `AGENTS.md` step 10; example `roadmap.md` Replanning

### Inferences (simulation feasibility, for benchmarking)
- **Easy to simulate:** G-T2/G-C2 and G-T3 interview and clarify answers, using a fixed "product owner brief" per task plus an LLM or rule-based responder that answers from it or accepts the agent's suggested defaults. `clarify-spec` already proposes defaults, which makes this deterministic. G-T4 plan approval can be auto-approved when "Open questions" is empty, or answered from the brief. G-T6 can be automated: approve if the report shows all ✅ and the coverage table is complete, otherwise re-prompt (mirrors README step 6, "Re-prompt until every check is ✅"). G-T7 can be auto-approved.
- **Moderately simulable:** G-T1 and G-C1 constitution answers, if the brief contains the stack, audience and scope. G-T5 deviation questions can be answered by a policy (e.g. "always keep the requirement; never add deps").
- **Hard to simulate faithfully:** G-C4 steering (taste and requirements that emerge during the work), G-T8/G-C6 replanning and merge judgement. A benchmark can replace these with scripted mid-project change requests (e.g. inject "add Vitest + responsive design rule" after feature 1, as the course does in Lesson 08) and an automatic merge after checks pass.
- Counting gates per feature (template ≈ 5–6 human touchpoints; course ≈ 2–4) is itself a benchmark dimension (human effort versus defect rate).

### Gaps
- No empirical data on how often agents violate the stop points (e.g. coding before approval) in either method.

---

## 7. How does this method relate to the broader SDD landscape (spec-first vs spec-anchored vs spec-as-source)?

### Takeaway
Using Böckeler's taxonomy, both the course method and the template are **spec-anchored**, or at least aim to be. Feature specs are kept in dated folders after delivery, and the constitution, roadmap and changelog are kept up to date as living context. Code stays the main artifact that humans can edit, so neither is spec-as-source. The template is more strongly anchored than the course: it requires spec/code synchronisation, records deviations and has a replanning step that updates specs "to match reality". Its rule that IDs never appear in code keeps the link one-directional (spec → code).

### Cited Findings
- Definitions (Birgitta Böckeler, martinfowler.com, 15 Oct 2025). Spec-first: "A well thought-out spec is written first, and then used in the AI-assisted development workflow for the task at hand." Spec-anchored: "The spec is kept even after the task is complete, to continue using it for evolution and maintenance of the respective feature." Spec-as-source: "The spec is the main source file over time, and only the spec is edited by the human, the human never touches the code." — [martinfowler.com](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- Böckeler classifies Kiro and GitHub spec-kit as spec-first in practice ("still what I would call spec-first only, not spec-anchored over time" for spec-kit). Tessl "explicitly aspires to a spec-anchored approach" and is experimenting with spec-as-source. — [martinfowler.com](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- The course keeps the dated feature-spec folders in the repo across phases (Video14 still holds `2026-04-06-feedback-form` alongside `2026-04-07-about-us-content`). It also updates existing feature specs when project-wide rules change ("Update the product specs and all feature specs to reflect this"). — [Course repo tree](https://api.github.com/repos/https-deeplearning-ai/sc-spec-driven-development-files/git/trees/main?recursive=1); [Lesson_08_prompts.md](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files/blob/main/prompts/Lesson_08_prompts.md)
- The course's "constitution" is described as the project's "immutable standards". — [Learn page](https://learn.deeplearning.ai/courses/spec-driven-development-with-coding-agents). The same term is used by GitHub spec-kit, and one secondary source says the course draws on spec-kit — [beri.net](https://www.beri.net/learning/dlai-spec-driven-development-coding-agents) (**unverified**).
- Template anchoring mechanisms: plan updated in the same commit as diverging code (`AGENTS.md` step 7); "Did the shipped code differ from its spec? Update the spec to match reality." (example `roadmap.md` replanning checklist); changelog "Deviations from spec" (`changelog/SKILL.md`); validation.md maps each check to the test names (`AGENTS.md` step 6).

### Inferences
- Compared with spec-kit (constitution → specify → plan → tasks → implement, generated by a CLI), the course method is lighter: no tooling, just prompts and two skills, and it bundles the "tasks" into plan.md task groups. The template adds spec-kit-like rigor (clarify step, IDs, checklists) while staying tool-free. It is a hybrid between the course's lightweight loop and spec-kit/Kiro-style requirement formalism. (The comparison of spec-kit commands is from general knowledge of spec-kit and was not re-verified in this session.)
- Neither method is spec-as-source: humans and agents edit code directly, and specs are not regenerated into code.
- Feature specs are dated snapshots and are not consolidated into one living system spec, so per-feature spec drift remains possible over time. The roadmap, constitution and changelog are the living layer. This places both at the "weak spec-anchored" end, which is a known limit worth testing in a benchmark.

### Gaps
- No public analysis that classifies the DeepLearning.AI course within Böckeler's taxonomy was found. The classification above is my own inference.

---

## Template packaging notes

**Files a benchmark template ("DLAI course + local extensions") would include**
- `AGENTS.md`: entry point (file map, 10-step feature workflow, boundaries). Main source of gates.
- `opencode.json`: auto-loads the constitution (OpenCode specific; for Claude Code, use a `CLAUDE.md` that imports or references the same files).
- `prompts.md`: per-step prompts in the course's lesson order (driver script for a simulated human).
- `.agents/skills/constitution/SKILL.md`, `.agents/skills/feature-spec/SKILL.md`, `.agents/skills/clarify-spec/SKILL.md`, `.agents/skills/changelog/SKILL.md`.
- `specs/mission.md`, `specs/tech-stack.md`, `specs/roadmap.md` as **TEMPLATE stubs** (filled per benchmark task by the `constitution` skill; their contents in this repo are project-specific and are not part of the method).
- `CHANGELOG.md` (empty, with the format comment), `backlog/README.md`.
- `examples/recipe-box/specs/**` (style reference: mission, tech-stack, roadmap and one feature folder with requirements/plan/validation). Optional but affects output quality; keep or drop it consistently across benchmark runs.
- `README.md` (human-facing; optional for agents).
- For a **course-faithful baseline** variant: the course repo's `skills/feature-spec/SKILL.md`, `skills/changelog/SKILL.md` (+ `scripts/changelog.py`) and `prompts/Lesson_04…13_prompts.md`, with no AGENTS.md boundaries, no clarify-spec, no IDs, and agent-performed merge. This variant isolates the effect of the template's extensions. — [Course repo](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files)

**Where human gates occur (template), in order**
1. Constitution interview → review "Assumptions to confirm" / `(?)` items → commit (`constitution` skill).
2. Feature-spec interview (goal, stories, out of scope, NFRs) (`feature-spec` step 3).
3. Clarify answers (≤7 questions) → agree to requirement edits → set `requirements.md` to **approved** (`clarify-spec`).
4. Resolve "Open questions" and **approve `plan.md`** (`AGENTS.md` steps 4–5).
5. During implementation: any deviation from requirements or any new dependency → ask (`AGENTS.md` step 7, boundaries).
6. Confirm the validation report (`AGENTS.md` step 9).
7. Approve the CHANGELOG entry and decide on large deviations (`changelog` steps 6, 9).
8. Review and **merge the PR**, then run the replanning checklist (`AGENTS.md` step 10; roadmap "Replanning").

Simulation guidance: gates 2–4, 6 and 7 can be scripted from a fixed task brief plus "accept suggested defaults / approve when checks are complete". Gates 1 and 5 need a brief with the stack and policy answers. Gate 8 (and the course's steering prompts) are best replaced by scripted change requests and automatic merge-on-green, and that replacement should be documented as a deviation from the real method.

**Where human gates occur (course baseline)**: constitution interview and refinements; feature interview and spec-edit prompts; the "Implement" go-ahead; steering and review prompts; ordering changelog + merge (agent merges); replanning prompts (Lessons 04–10 prompt files).
