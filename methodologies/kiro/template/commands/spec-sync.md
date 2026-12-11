---
description: Kiro — bring design.md and tasks.md back in line after a spec change
---
<!-- Reproduction of the Kiro spec workflow from kiro.dev/docs/specs (snapshot 2026-12-10) for use outside the Kiro IDE. Not Kiro's own prompt. -->

Feature: $ARGUMENTS

A spec file in `.kiro/specs/<feature>/` was edited. Compare `requirements.md` → `design.md` → `tasks.md` and the
code:

1. Update `design.md` for any changed or new criteria.
2. Update `tasks.md`: add tasks for new work (citing criteria), mark tasks already done in the code as ticked,
   and flag ticked tasks whose criteria changed (untick them and say why).
3. Report every change. Do not write code.
