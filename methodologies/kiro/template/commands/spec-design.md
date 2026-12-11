---
description: Kiro step 2 — write design.md from approved requirements
---
<!-- Reproduction of the Kiro spec workflow from kiro.dev/docs/specs (snapshot 2026-12-10) for use outside the Kiro IDE. Not Kiro's own prompt. -->

Feature: $ARGUMENTS

Requirements in `.kiro/specs/<feature>/requirements.md` are approved. Research the codebase and any library you
would use, then write `.kiro/specs/<feature>/design.md` from `.kiro/templates/design.md`:
Overview, Architecture (a Mermaid diagram), Components and Interfaces, Data Models, Error Handling,
Testing Strategy. Name which acceptance criteria each component satisfies; every criterion must be covered.
Follow `.kiro/steering/tech.md` and `structure.md`.

Stop and ask: "Does the design look good? If so, run /spec-tasks <feature>." Revise until approved.
Do not write code.
