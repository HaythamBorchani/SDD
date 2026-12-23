# Design

## Context

- `pilot/runner.py:execute` holds the step loop:
  - fresh or resumed sessions;
  - `repeat_until` loops;
  - question replies (a final message ending in "?"), at most 2 per step;
  - wall and cost caps;
  - outcome classes.
- `pilot/agent.py:call_agent` is the headless Claude Code call (`claude -p`, stream-json, prompt on stdin).
- Tests drive the loop with `tests/fixtures/fake_claude.py`, which replays scripted turns and logs each call.
- The protocol (§3, §5) requires:
  - caps of 8 corrective interventions and 60 stakeholder turns;
  - the run ends on a third rejection of the same issue;
  - every reply reaches the agent as a user turn;
  - a log of all exchanges.

## Goals / Non-Goals

**Goals:**
- One loop, in `driver/`, that both the pilot and the Harbor agent (2.2b) will call.
- Stakeholders are plugged in through an interface, so the fixed-reply policy, the HTTP service and test doubles
  are interchangeable.
- The pilot's agent calls and outcomes are unchanged. Its existing tests pass without changes other than imports.

**Non-Goals:**
- The `api` backend, the stakeholder service itself, the leakage audit.

## Decisions

1. **Module layout.**
   - `driver/backend.py` is the moved `call_agent`, `AgentResult`, `Usage` and `AgentStartError`.
   - `driver/stakeholder.py` holds `GateRequest`, `GateReply`, the `Stakeholder` protocol, `FixedReplyStakeholder`
     and `HttpStakeholder`.
   - `driver/loop.py` holds `DriverSettings`, `Exchange`, `Call`, `Execution` and `drive()`.

   `pilot/runner.py` keeps workspace preparation and `run_once`. `execute()` becomes a thin wrapper that builds
   the driver settings and the fixed-reply stakeholder. *Alternative:* leave the loop in the pilot and copy it
   for Harbor later. Rejected: two loops would drift, and the architecture rule puts agent calls in `driver/`.
2. **Errors.** A new `DriverError` base lives in `driver/`. `AgentStartError` and `StakeholderError` derive from
   it. The pilot catches both inside `execute()` and turns them into `infra_failure`, as it did for
   `AgentStartError`. *Alternative:* keep deriving from `PilotError`. Rejected, because the driver must not
   depend on the pilot.
3. **Gate kinds.**
   - Headless steps get `gate: continue | approval | review`.
   - Questions are handled after every step.
   - **Deviation from protocol §5:** its four-row gate table had "question" as a per-phase action. Here, question
     handling applies everywhere, because any step may ask and every arm gets the same channel. The table's
     "go/continue" maps to `continue`.
4. **What the approver sees.**
   - `git status --porcelain --untracked-files=all` in the workspace lists the changed files; each file's text
     is read. Binary files (those that fail UTF-8 decoding) are listed with a placeholder.
   - Limits: 100 KB per file, 400 KB per request. A shortened file ends with a `[cut at N bytes]` note.
   - Git's ignore rules apply, so installed tool caches the methodology ignores are skipped.
5. **Counting.**
   - `interventions` keeps its pilot meaning: every stakeholder text sent to the agent (answers and corrections).
   - `corrective_interventions` counts rejections only.
   - `stakeholder_turns` counts every stakeholder response, approvals included.
   - Reviews are logged but count toward none of these, because no one replied.

   The caps check `corrective_interventions > max_corrective` and `stakeholder_turns > max_stakeholder_turns`.
   Each check runs after the counter is increased and before anything is sent to the agent.
6. **Third rejection.** Rejections are counted per step name. On the third rejection of the same step, the run
   ends. The protocol says "the same issue", but the driver cannot compare issues until the stakeholder returns
   reason codes (row 2.5). Counting per gate is the closest observable proxy, and the rubric approver's reason
   codes can refine it later.
7. **HTTP client.**
   - It uses `urllib.request` to `POST <url>` with `GateRequest` as JSON, and reads `GateReply` as JSON.
   - Timeout: 120 s.
   - Connection errors, non-2xx statuses and validation errors raise `StakeholderError` naming the URL.
   - The service's API is just these two models, so row 2.5 can build the server against them.
8. **Records.** `RunRecord` gains three fields, all with defaults: `exchanges: list[Exchange] = []`,
   `corrective_interventions: int = 0` and `stakeholder_turns: int = 0`. Old JSON still validates.

## Risks / Trade-offs

- [The approval rubric needs the hidden brief, which doesn't exist yet] → Until row 2.5, the only stakeholder is
  the fixed-reply one, which approves everything. That matches the protocol's rubber-stamp control.
- [Questions asked through the question tool, not as text, are missed] → The 2.2b spike checks how Spec Kit asks.
  The loop has one function that decides "is this a question", to extend then.
- [Large workspaces inflate approval requests] → The per-file and total limits, plus git's ignore rules.
