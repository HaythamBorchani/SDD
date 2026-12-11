---
description: Kiro optional step — find ambiguity and gaps in requirements.md
---
<!-- Reproduction of the Kiro spec workflow from kiro.dev/docs/specs (snapshot 2026-12-10) for use outside the Kiro IDE. Not Kiro's own prompt. -->

Feature: $ARGUMENTS

Read `.kiro/specs/<feature>/requirements.md` and the steering files. Report, citing criterion ids (e.g. 2.3):

- inconsistencies and conflicts between criteria;
- ambiguous terms (fast, valid, large…) that need a number or a definition;
- unstated assumptions;
- missing edge cases, error cases and limits;
- criteria that are not testable.

Ask at most five questions, most important first. After the user answers, update `requirements.md` and list
what changed. Do not write design or code.
