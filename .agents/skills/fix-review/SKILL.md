---
name: fix-review
description: Fix the issues found in a review of the current feature branch (an agent's review list or the human's own notes), one at a time, test-first, keeping code and specs in sync. Use after a review, when the user asks to fix review findings or "fix these issues".
---

# Fix-review skill

Use this on a feature branch after a review (step 7 in `prompts.md`) or when the user pastes their own list of issues.
You fix only the issues on the list. You do NOT add features, refactor beyond the issue, or merge.

## Steps

1. Read `AGENTS.md`, `specs/tech-stack.md`, and the current feature's `requirements.md`, `plan.md` and `validation.md`.
2. Get the list of issues: from the user's message, a file they name, or the latest review in this conversation.
   If there is no list, ask for one and stop.
3. Number the issues and sort each into one kind:
   - **Bug**: the code is wrong against `requirements.md` or `validation.md`.
   - **Quality**: the code breaks a rule in `tech-stack.md` (naming, structure, comments, spec references in code…).
   - **Missing test**: a check or edge case has no test.
   - **Spec**: `plan.md` or `validation.md` no longer matches the code, or is unclear.
   - **Requirement change**: fixing it would change `requirements.md`, `mission.md`, `tech-stack.md` or `roadmap.md`.
   - **Disagree**: you think it is not an issue; say why in one sentence.
4. Show the numbered table (# | issue | kind | proposed fix) and wait for the user to confirm which to fix.
   Items of kind **Requirement change** and **Disagree** are never fixed without an explicit yes.
5. Run the full test suite once and note the result, so later failures can be told apart from existing ones.
6. Fix the confirmed issues one at a time, in this order: bugs, missing tests, quality, spec.
   - **Bug**: first write a test, named after the behaviour, that fails because of the bug; then fix the code until it passes.
   - **Missing test**: write the test and write its name next to its check in `validation.md`.
     If it fails, it has found a bug: tell the user and treat it as a bug.
   - **Quality**: change the code without changing behaviour; the tests must pass unchanged.
   - **Spec**: update `plan.md` or `validation.md` so it describes the code that exists.
7. After each fix: run the tests, then commit with a message that says what was wrong and why it is fixed.
   Group small fixes of the same kind into one commit if they touch the same file.
8. Run every check in `validation.md` and report using its report format.
9. Finish with the table again, adding a Status column (✅ fixed + commit, ⏭ skipped + reason, ❓ needs your decision). Stop.

## Rules

- Never delete, skip or weaken a test to make a fix pass. If a test looks wrong, list it as a **Disagree** issue.
- If a fix would differ from `requirements.md`, stop and ask (same rule as the feature workflow in `AGENTS.md`).
- No dependency outside `tech-stack.md` without asking; no edits to committed migrations.
- No spec references (requirement or check IDs, spec paths, phase names) in code, comments or test names.
- Don't touch issues that weren't confirmed, even if you notice them: add them to the final table as new items.
