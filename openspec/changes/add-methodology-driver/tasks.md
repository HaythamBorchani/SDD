# Tasks

## 1. Move the agent call into the driver

- [x] 1.1 Point the agent-call tests at `sddbench.driver.backend` and confirm they fail (module missing).
- [x] 1.2 Move `pilot/agent.py` to `driver/backend.py` with a `DriverError` base, and update the pilot's imports.
  Verify: the full suite passes.

## 2. Stakeholders

- [x] 2.1 Write tests: the fixed-reply stakeholder answers questions with its text and approves every approval
  request; the HTTP stakeholder posts the request to a local test server and returns its reply; an unreachable
  address, a 500 status and an unreadable body each raise a stakeholder error naming the URL. Confirm they fail.
- [x] 2.2 Implement `driver/stakeholder.py` until 2.1 passes.

## 3. The driver loop

- [x] 3.1 Write tests with the fake agent and a scripted stakeholder:
  - a question is answered in the same session and logged;
  - the per-step limit is respected;
  - an approval on the first request makes no agent call;
  - reject-then-approve sends the reason, counts one correction and continues;
  - the third rejection at one gate ends the run as a cap hit naming the gate;
  - the corrective cap and the stakeholder-turn guard end the run;
  - a review gate is logged without any call;
  - the approval request carries the changed files, with large files cut;
  - an unreachable stakeholder gives an infrastructure failure.

  Add schema tests for the `gate` field. Confirm they fail.
- [x] 3.2 Implement `driver/loop.py` and the `gate` field until 3.1 passes.

## 4. Pilot on the driver

- [ ] 4.1 Write tests: a pilot run that answers one question records one question exchange, one stakeholder
  turn and no correction; a record JSON without the new fields still loads. Confirm they fail.
- [ ] 4.2 Make `pilot/runner.py` delegate to the driver, add the record fields, and mark the Spec Kit (Specify,
  Plan) and OpenSpec (Propose) approval gates. Verify: every existing pilot test still passes.

## 5. Finish

- [ ] 5.1 Run `python -m pytest`, `ruff check .`, `ruff format --check .`, `mypy --strict src` and `sddbench
  validate`; all clean.
- [ ] 5.2 Split roadmap row 2.2 into 2.2a (this, done) and 2.2b (spikes and the Harbor agent, needs Docker), add
  the CHANGELOG entry, update the protocol's gate-mapping note, and rebuild the hub.

## Workflow follow-up

- `openspec archive add-methodology-driver --yes`, push, open the pull request; the owner merges.
