---
description: Kiro step 3 — break the approved design into tasks.md
---
<!-- Reproduction of the Kiro spec workflow from kiro.dev/docs/specs (snapshot 2026-12-10) for use outside the Kiro IDE. Not Kiro's own prompt. -->

Feature: $ARGUMENTS

Requirements and design in `.kiro/specs/<feature>/` are approved. Write `.kiro/specs/<feature>/tasks.md` from
`.kiro/templates/tasks.md`:

- a checklist of **coding tasks only**, at most two levels, in an order where each step builds on the last;
- test-first: a task that writes failing tests comes before the task that makes them pass;
- each leaf task ends with `_Requirements: X.Y, …_`;
- mark optional tasks (nice-to-have tests, polish) with `*` after the checkbox.

Before stopping, check that every acceptance criterion in `requirements.md` is cited by at least one task;
list any that are not and add tasks for them.

Stop and ask: "Do the tasks look good? If so, run /spec-execute <feature> 1.1." Do not write code.
