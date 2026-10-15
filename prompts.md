# Prompts cheat sheet (Claude Code)

Prompts for each step of the spec-driven loop, following the order of the DeepLearning.AI
"Spec-Driven Development with Coding Agents" course. They are written for this repo's files and skills;
the author's original prompts are in the course repo: https://github.com/ed-an/agents/tree/main/prompts

**Tips**

- Like the course, the prompts ask Claude Code to interview you with its **AskUserQuestion** tool
  before writing. It takes at most 4 multiple-choice questions per call, so longer interviews come in rounds;
  you can always pick "Other" and type your own answer.
- Each skill is also a slash command: `/constitution`, `/feature-spec`, `/clarify-spec`, `/changelog`.
  "Use the <name> skill…" works too.
- Permission modes (Shift+Tab): **Default** for steps that should only produce specs (it asks before
  every edit, so approve edits to `specs/` only), **Plan mode** for read-only reviews, **Accept edits** or
  **auto** for implementation.
- **In OpenCode:** replace "with the AskUserQuestion tool" by "in one message"; use the **Plan** agent (Tab)
  for spec steps and **Build** for implementation.
- Each prompt with `<…>` needs you to fill in the placeholder.

---

## 1. Constitution (course lesson 4)

**New project**

> We are building <one-sentence description>. <Optional: stakeholder notes are in <file>.>
> Use the constitution skill to create specs/mission.md, specs/tech-stack.md and specs/roadmap.md.
> The roadmap must be split into very small phases of work.
> Interview me about all three files with the AskUserQuestion tool, and wait for my answers before writing any file.

**Refine it** (one change per prompt, so each is easy to review)

> Use <language/framework> on the server and recommend a framework, with one sentence on why.

> Add these target audiences to the mission: <audience 1>, <audience 2>.

> Add to the tech stack that we use <tool>, and why.

## 2. Feature spec (lessons 5 and 12)

> /feature-spec (or: Use the feature-spec skill on the next phase in specs/roadmap.md.)

What the skill does, if you ever need to run it without the skill:

> Take the next planned phase in specs/roadmap.md and create a branch for it.
> Create specs/YYYY-MM-DD-<feature-name>/ with plan.md (numbered task groups), requirements.md
> (scope, decisions, context) and validation.md (how we know it's done and can be merged).
> Follow specs/mission.md and specs/tech-stack.md.
> Interview me about the three files with the AskUserQuestion tool, and wait for my answers before writing any file.

**Change the spec before coding**

> Add a task group to plan.md for <change>, and update requirements.md and validation.md so all three stay consistent.

## 3. Clarify (extra step, not in the course)

> /clarify-spec specs/<feature-folder>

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

Claude Code can run subagents, so you can give each angle its own context (run it in plan mode so nothing changes):

> Use three subagents for the review, one per angle, then merge their findings into one list.

Claude Code also has a built-in `/code-review` command for a quick correctness pass on the branch diff.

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
> Interview me about the mission, the target audience and any gaps in the tech stack with the AskUserQuestion tool,
> and wait for my answers before writing any file.

## 11. Turn a repeated prompt into a skill (lesson 12)

> I keep repeating this prompt. Turn it into a local skill in .claude/skills/<skill-name>/SKILL.md
> with a clear description of when to use it. Here is the prompt: <paste the prompt>

## 12. Check the agent, not just the code (lesson 13)

> Which parts of our code need more tests? List them with the requirement IDs they relate to.

Try the same prompt in another agent or model on the same repo. If the specs are good,
the answers should be close, which is the point of keeping everything in `specs/` rather than in chat.
