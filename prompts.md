# Prompts cheat sheet (OpenCode)

Prompts for each step of the spec-driven loop, following the order of the DeepLearning.AI
"Spec-Driven Development with Coding Agents" course. They are written for this repo's files and skills;
the author's original prompts are in the course repo: https://github.com/ed-an/agents/tree/main/prompts

**Tips**

- The course forces Claude Code's AskUserQuestion tool so the agent interviews you before writing.
  In OpenCode, the phrase **"Ask me your questions first and wait for my answers before writing any file"**
  does the same job, whichever question tool your version has.
- Use the **Plan** agent (Tab) for steps that should only produce specs, and **Build** for implementation.
  Plan asks your permission before every edit, so approve edits to `specs/` only.
- Each prompt with `<…>` needs you to fill in the placeholder.

---

## 1. Constitution (course lesson 4)

**New project**

> We are building <one-sentence description>. <Optional: stakeholder notes are in <file>.>
> Use the constitution skill to create specs/mission.md, specs/tech-stack.md and specs/roadmap.md.
> The roadmap must be split into very small phases of work.
> Ask me your questions about all three files in one message first, and wait for my answers before writing any file.

**Refine it** (one change per prompt, so each is easy to review)

> Use <language/framework> on the server and recommend a framework, with one sentence on why.

> Add these target audiences to the mission: <audience 1>, <audience 2>.

> Add to the tech stack that we use <tool>, and why.

## 2. Feature spec (lessons 5 and 12)

> Use the feature-spec skill on the next phase in specs/roadmap.md.

What the skill does, if you ever need to run it without the skill:

> Take the next planned phase in specs/roadmap.md and create a branch for it.
> Create specs/YYYY-MM-DD-<feature-name>/ with plan.md (numbered task groups), requirements.md
> (scope, decisions, context) and validation.md (how we know it's done and can be merged).
> Follow specs/mission.md and specs/tech-stack.md.
> Ask me your questions about the three files in one message first, and wait for my answers before writing any file.

**Change the spec before coding**

> Add a task group to plan.md for <change>, and update requirements.md and validation.md so all three stay consistent.

## 3. Clarify (extra step, not in the course)

> Use the clarify-spec skill on specs/<feature-folder>.

After answering:

> Record my answers in the Clarifications table. If all questions are answered, mark requirements.md as approved.

## 4. Implement (lesson 6)

> The spec is approved. Follow the feature workflow in AGENTS.md:
> write the tests from validation.md first and show me they fail, then implement the task groups one by one, committing after each group.

Shorter, once the habit is set:

> Implement the remaining task groups.

## 5. Change course mid-feature (lesson 7)

Change the code and the spec together, so they never drift apart:

> Update specs/<feature-folder>/plan.md and the code to <change>.

If the agent changed code without the spec:

> Update the spec to capture <decision we just made>.

## 6. Validate (lesson 8)

> Run every check in validation.md and report using its report format, including the coverage table.

**Add a project-wide rule** (e.g. a test framework or responsive design)

> Add to specs/tech-stack.md that we <rule>. Then update the existing feature specs and the code to follow it.

> Write a test suite for <area> using the test framework in specs/tech-stack.md.

## 7. Review (lesson 9)

> Do a deep review of all changes on this branch. Look at them from three angles — correctness against the spec,
> code quality against specs/tech-stack.md, and tests/edge cases — and list anything that's wrong or could be better.
> Don't change code yet.

OpenCode has subagents, so you can give each angle its own context:

> Use three subagents for the review, one per angle, then merge their findings into one list.

## 8. Changelog and finish the phase (lessons 7–8)

> Use the changelog skill to update CHANGELOG.md with the work on this branch.

> Mark this phase as done in specs/roadmap.md, commit, and open a pull request into main. Don't merge it.

(The course lets the agent merge and delete the branch itself. This repo's rule is that you merge.)

## 9. Replan (lessons 8–10)

> Go through the replanning checklist at the bottom of specs/roadmap.md with me, one item at a time.

> Combine roadmap phases <x> to <y> into a single phase <n>.

> Based on what we just built, is there anything in the specs that needs clarifying or updating?

## 10. Existing codebase (lesson 11)

> This is an existing codebase. Use the constitution skill to document it in specs/.
> Base the roadmap on <TODO.md / the issue list>, in very small phases.
> Interview me about the mission, the target audience and any gaps in the tech stack, in one message,
> and wait for my answers before writing any file.

## 11. Turn a repeated prompt into a skill (lesson 12)

> I keep repeating this prompt. Turn it into a local skill in .agents/skills/<skill-name>/SKILL.md
> with a clear description of when to use it. Here is the prompt: <paste the prompt>

## 12. Check the agent, not just the code (lesson 13)

> Which parts of our code need more tests? List them with the requirement IDs they relate to.

Try the same prompt in another agent or model on the same repo. If the specs are good,
the answers should be close, which is the point of keeping everything in `specs/` rather than in chat.

## 13. Remove spec references from existing code (extra step, not in the course)

Rule: specs point to code, never the other way round. No requirement or check IDs (`R3`, `V07`…),
spec paths or phase names in code, comments, docstrings or test names. Use these prompts on a project
that already has them, e.g. one built with an older version of this template or another SDD tool.
Run them one at a time, on their own branch, between features.

**1. Adopt the rule** (skip if `specs/tech-stack.md` already has "No spec references in code")

> In specs/tech-stack.md, replace any rule that puts check IDs in test names with these two rules:
> "No spec references in code: code, comments, docstrings, test names, test markers/tags and log messages
> never mention requirement or check IDs, spec folder paths or roadmap phases; comments explain why in plain words."
> and "Test names describe the behaviour they check, never a spec ID; each check in validation.md names
> the test(s) that cover it." Make the same change in AGENTS.md and .agents/skills/feature-spec/SKILL.md.
> Commit it on its own with the reason in the message.

**2. Audit** (read-only)

> Find every spec reference in the code and tests: requirement, story or check IDs (R1, NF2, US3, V07, M01, A03…),
> spec folder paths, phase names, and test markers or tags that carry them. Ignore specs/, CHANGELOG.md and git history.
> List them by file in a table: location | current text | proposed replacement
> (a behaviour-based test name, a plain-words "why" comment, or "delete: the code already says it").
> Don't change anything yet.

**3. Clean up**

> Create the branch chore/remove-spec-references. Apply the replacements from the audit.
> Only rename tests and rewrite or delete comments: no change in behaviour, no test deleted or weakened.
> Run the full test suite before and after: same number of tests, all passing.
> In every specs/*/validation.md, write the new test name(s) next to each check so the mapping isn't lost.
> Commit per area, show me the list of renamed tests, then open a PR. Don't merge it.

**4. Keep it clean** (before each PR, or add it to the review in step 7)

> Check the diff of this branch for spec references in code, comments or test names, and fix any you find.

## 14. Document a project with many packages: packages and methodology (extra step, not in the course)

Uses the commands and subagents in `.opencode/` (OpenCode V2). They write two kinds of page:
**package pages** (`docs/packages/<package>.md`: what each package offers) and **methodology pages**
(`docs/methodology/<topic>.md`: how and why the project does something from start to finish).
`doc-writer` writes, `doc-reviewer` scores without editing, and `/doc-loop` sends the reviewer's remarks
back to the writer until the page passes. Work on a `docs/<topic>` branch.

**Setup, once**

- In `.opencode/agents/doc-reviewer.md`, uncomment `model:` and set a model from a different provider
  from the writer's (`opencode models` lists the exact IDs; the provider must be connected).
- Optional: in `doc-reviewer.md`, change the criteria tables or the PASS threshold to match your standards.

**1. Map packages and methodology topics** (writes only `docs/doc-map.md`)

> /doc-map

or, for part of a monorepo:

> /doc-map packages/api and everything it depends on

Check the map before going on, and fix it by hand: the writer uses its terms and the reviewer checks against them.
Look closely at:
- the glossary;
- the proposed methodology topics: merge, split, rename or add the ones the agent can't see,
  such as a review habit that lives only in people's heads;
- `## Open questions`, especially places where process files and code disagree.

**2. Calibrate on one page of each kind**

> /doc-loop <package-name>

> /doc-loop methodology <topic>

Read both pages and their score tables. If the reviewer is too lenient or too strict, adjust its criteria
or caps before running it on everything.

**3. Document everything** (packages first, since methodology pages link to them)

> /doc-loop all

or one kind at a time:

> /doc-loop packages

> /doc-loop methodology

**4. Fill in what only you know**

The final report lists every "Rationale: not recorded" and every discrepancy between process files and code.
Answer them, then:

> Add these rationales to docs/methodology/<topic>.md, citing me as the source: <answers>.
> Then run /doc-loop methodology <topic>.

For a discrepancy, decide which side is right and fix that side (the code, or the process file) in its own
branch, before re-running the loop.

**5. Keep docs in step with the project**

After a feature that changes a package's public API:

> /doc-loop <package-name>

After a change to a workflow, CI job, script or process file:

> /doc-loop methodology <topic>

> Run /doc-map again and tell me which package and methodology pages are now out of date.

**Variants**

> Use the doc-reviewer subagent only, on <page path>, and show me its scores. Don't change anything.

> /doc-loop methodology <topic>, but stop at 9.0 instead of 8.0 and allow up to 7 rounds.
