# Project rules

<!-- Same sections as the upstream CLAUDE.md, stack-neutral. Fill them in. -->

## Project awareness and context
- Read `PRPs/` and `INITIAL.md` at the start of a new conversation to understand the work.
- Stack: <language, framework, versions>. Commands: test `<…>`, lint `<…>`, run `<…>`.

## Code structure
- Never create a file longer than <500> lines; split into modules by responsibility.
- Layout: <where code, tests and configuration live>.

## Testing and reliability
- Write tests for every new function or command: one expected case, one edge case, one failure case.
- Tests live in `<tests/>` mirroring the code layout.

## Task completion
- A PRP is done when every validation command in it passes.

## Style and documentation
- <formatter, linter, naming>; explain non-obvious code with a short "why" comment.

## AI behaviour rules
- Never assume missing context: ask. Never invent libraries or functions. Confirm paths exist before using them.
- Never delete or overwrite existing code unless the PRP says so.
