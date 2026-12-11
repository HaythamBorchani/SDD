---
description: Kiro step 4 — implement exactly one task from tasks.md
---
<!-- Reproduction of the Kiro spec workflow from kiro.dev/docs/specs (snapshot 2026-12-10) for use outside the Kiro IDE. Not Kiro's own prompt. -->

Feature and task id: $ARGUMENTS (if no id is given, take the first unticked non-optional task)

1. Read `requirements.md`, `design.md` and `tasks.md` in `.kiro/specs/<feature>/`, and the steering files.
2. Implement **only** that task (and its sub-tasks). Do not start the next one.
3. Verify it against the acceptance criteria it cites: run the tests and show the result.
4. Tick the task in `tasks.md`.
5. Stop and report what changed, the test result, and the next task id.
