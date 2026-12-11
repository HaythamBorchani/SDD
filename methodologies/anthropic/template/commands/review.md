---
description: Subagent review of the diff against SPEC.md
---
Use a subagent to review the current diff against `SPEC.md` $ARGUMENTS. It should check that every requirement
is implemented, every listed edge case has a test, nothing out of scope was added, and the code follows the
project rules. It returns a list of findings with file and line. Then fix the findings that are real, rerun the
tests, and report what changed.
