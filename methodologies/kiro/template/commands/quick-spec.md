---
description: Kiro-style quick spec for a small change — requirements, design notes and tasks in one go
---
<!-- Reproduction of the Kiro spec workflow from kiro.dev/docs/specs (snapshot 2026-12-10) for use outside the Kiro IDE. Not Kiro's own prompt. -->

Change: $ARGUMENTS

For a small change only (one or two files). Create `.kiro/specs/<feature>/` with short `requirements.md`
(EARS criteria), a few-line `design.md` and `tasks.md`, all in one pass, then ask once: "Does this spec look
good?" After approval, execute the tasks in order, test-first, ticking each, and report.
For a bug, use `.kiro/templates/bugfix.md` instead of requirements.md.
