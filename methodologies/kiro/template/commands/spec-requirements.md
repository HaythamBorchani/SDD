---
description: Kiro step 1 — draft requirements.md with user stories and EARS acceptance criteria
---
<!-- Reproduction of the Kiro spec workflow from kiro.dev/docs/specs (snapshot 2026-12-10) for use outside the Kiro IDE. Not Kiro's own prompt. -->

Feature and idea: $ARGUMENTS

1. Read the steering files in `.kiro/steering/` and the relevant code.
2. Derive a kebab-case feature name from the first word of the arguments (or from the idea).
3. Create `.kiro/specs/<feature-name>/requirements.md` from `.kiro/templates/requirements.md`.
   Draft it **without asking questions first**: an introduction, then numbered requirements, each with a user
   story and numbered EARS acceptance criteria. Cover edge cases, error cases and limits.
4. Each criterion states one observable, testable behaviour. No implementation details.
5. Stop and ask: "Do the requirements look good? If so, run /spec-design <feature-name>." Revise on feedback
   until the user approves. Do not write design or code.
