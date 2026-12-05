---
description: Write a documentation page (package or methodology), then review and fix it in a loop until it passes (max 5 rounds)
---
Document: $ARGUMENTS

You orchestrate: you do not write or score documentation yourself, the doc-writer and doc-reviewer
subagents do.

## Target

`$ARGUMENTS` is one of:

| Argument | Pages |
|----------|-------|
| `<package>` | `docs/packages/<package>.md` |
| `methodology <topic>` | `docs/methodology/<topic>.md` |
| `packages` | every package in `docs/doc-map.md`, in the table's order (dependencies first) |
| `methodology` | every topic in `docs/doc-map.md`, in the table's order |
| `all` | `packages` first, then `methodology`, because methodology pages link to package pages |

If `docs/doc-map.md` does not exist, stop and tell me to run `/doc-map` first.
If the target is not in the map, stop and say so rather than guessing.
For several pages, run the loop below for each page, one at a time.

## Loop, for one page

1. **Write.** Launch the doc-writer subagent: "Write the <package | methodology> page <path> for
   <package at <dir> | the topic <topic>: <its question>, sources <sources from the map>>." Wait for its report.
2. **Review.** Launch the doc-reviewer subagent, in a new child session each round so it judges the page
   fresh: "Review <path>." Wait for its report.
3. **Decide**, using only the reviewer's `VERDICT` and `SCORE_GLOBAL` lines:
   - `VERDICT: PASS` → stop, the page is done.
   - Round 5 reached → stop, and report the page as not passing.
   - `SCORE_GLOBAL` has not gone up for two rounds in a row → stop: the loop is stuck, report it.
   - Otherwise → go to step 4.
4. **Fix.** Launch the doc-writer subagent with the reviewer's `REMARKS` pasted word for word:
   "Fix these remarks in <path>, and change nothing else: <remarks>." Wait for its report,
   then go back to step 2.

If the reviewer's answer doesn't follow its format, ask it once to answer again in its format.
If it fails again, stop the loop for that page and report it.

## Final report

For each page, a table with one row per round, with the criterion names the reviewer used for that kind:

| Round | <criterion 1> | … | <criterion 5> | Global | Verdict |

Then: final status (passed / not passing after 5 rounds / stuck), the remarks still open, the remarks the
writer disputed and why, and anything either agent could not confirm.
For methodology pages, also list every "Rationale: not recorded" and every discrepancy between process files
and code: only a human can settle those.
For several pages, end with a summary table: `Page | Kind | Rounds | Final score | Status`.
