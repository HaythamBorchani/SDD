# Module review & refactor prompt (multi-agent)

Prompt for a coding assistant to review one module of a package with parallel sub-agents,
each checking one aspect, then optionally refactor it after human approval.
Replace the `<...>` placeholders before use.

```
You are reviewing and, where it is worth it, refactoring one module of my package.

TARGET
- Package: <package name>
- Module: <path/to/module.py>
- Context: <1–2 lines on what the module does and who calls it>
- Constraints: <e.g. public API must not change / Python 3.11+ / no new dependencies>

PHASE 0: ORIENT (you, before spawning anything)
1. Read the target module in full.
2. Find its callers, its imports, and its existing tests (search the repo).
3. Run the existing test suite once and record the baseline (pass/fail, coverage if available).
4. Write a short brief (purpose, public API, dependencies, test files, baseline results).
   Give this brief to every sub-agent so none of them has to rediscover it.

PHASE 1: PARALLEL REVIEW (sub-agents, read-only)
Spawn these sub-agents in parallel. Each one only reads and reports. None of them edits files.
Each returns findings as: [severity: high/med/low] file:line, the issue, why it matters, and a suggested fix.
Each finding must include a concrete failure case or justification, not just a matter of taste.

1. Correctness & edge cases: logic bugs, unhandled inputs (None, empty, huge, unicode),
   error handling, off-by-one errors, mutable defaults, resource leaks, concurrency issues.
2. API & design: public surface, naming, cohesion, coupling, single responsibility,
   leaky abstractions, things that belong in another module, backward-compatibility risks.
3. Readability & maintainability: complexity hotspots, long functions, duplication,
   dead code, magic values, unclear names, comments or docstrings that no longer match the code.
4. Types & docs: type-hint completeness and accuracy (run mypy/pyright if configured),
   docstrings on public functions, examples that are wrong.
5. Performance: needless work in loops, repeated I/O, quadratic patterns, missing caching.
   Only flag what matters at realistic input sizes, and say what those sizes are.
6. Tests: what is untested (branches, error paths, edge cases), brittle tests,
   tests coupled to implementation details. List the specific tests that are missing.
<optional 7. Security: input validation, injection, unsafe deserialization, secrets, path handling>

PHASE 2: CONSOLIDATE (you)
- Merge all findings, remove duplicates, and resolve contradictions between agents (say how).
- Drop anything that is pure style preference with no concrete benefit.
- Produce a prioritized report: High / Medium / Low, with an effort estimate per item.
- Propose a refactor plan as small, independent, ordered steps. Mark which steps change behavior.
- STOP HERE and wait for my approval before changing any code.

PHASE 3: REFACTOR (after I approve, for the steps I select)
- First add any missing tests that pin down current behavior (characterization tests).
- Apply one step at a time, run the full test suite after each, and keep each step a separate commit.
- Do not change the public API unless I explicitly approved that step.
- If a step breaks tests, revert it and report why instead of forcing it through.
- Finally, spawn one fresh sub-agent that did not see the earlier work to review the final diff
  for regressions and unintended behavior changes.

OUTPUT
- The Phase 2 report as markdown (also save it to REVIEW_<module>.md).
- After Phase 3: a summary of what changed, which tests were added, and before/after test results.
- Anything you chose not to fix, with the reason.

RULES
- Refactoring is optional. If the module is already in good shape, say so and propose only the fixes that are worth making.
- No speculative abstractions and no rewrites just for the sake of it.
- If something is ambiguous (for example, whether a behavior is intended), ask me instead of guessing.
```
