# Project rules

<!-- Project facts: fill these in. -->
- Stack: <language, framework, versions>
- Test command: `<…>`
- Lint command: `<…>`
- Conventions: <naming, layout, what not to use>

## Working method

- Specs live in `SPEC.md` (or `specs/<feature>.md` when there are several): requirements, edge cases,
  definition of done. The spec is the contract; code follows it.
- Build in a fresh session from the written spec, not from chat history.
- Write tests for every requirement and listed edge case; run them before saying you are done.
- Prefer small, verifiable steps; show test output as evidence.
