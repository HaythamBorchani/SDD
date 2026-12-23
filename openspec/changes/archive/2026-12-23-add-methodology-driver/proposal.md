# Proposal

## Why

Roadmap 2.2, first part. The protocol's driver must route every methodology gate to a simulated stakeholder,
cap corrective interventions and stakeholder turns, and log each exchange (protocol §3 and §5). The local pilot
has a step loop, but it answers every question with one fixed reply, has no approval gates and no exchange log.
It also calls Claude Code from `pilot/`, which breaks the rule that only `src/sddbench/driver/` talks to the
agent. This part needs neither Docker nor a live agent. The Harbor spikes and the custom Harbor agent wait for
Docker (roadmap 2.0).

## What Changes

- New `src/sddbench/driver/` package:
  - the `plan` backend: the headless Claude Code call, moved here from the pilot unchanged;
  - a stakeholder interface with two implementations:
    - a fixed-reply stakeholder: the pilot's policy, and the protocol's rubber-stamp control;
    - an HTTP client for the stakeholder service, which row 2.5 builds;
  - the step loop. It sends each headless step to the agent and answers the agent's questions through the
    stakeholder. At approval gates it asks the stakeholder to approve the files changed so far, and sends each
    rejection back to the agent as a correction. It logs every exchange and enforces the caps:
    - wall time and token cost (as today);
    - 8 corrective interventions;
    - a third rejection at the same gate;
    - 60 stakeholder turns.
- Headless steps in `meta.yaml` get an optional `gate`: `continue` (default), `approval` or `review`. The
  Spec Kit arm marks Specify and Plan as approvals, and the OpenSpec arm marks Propose.
- The pilot runs through the driver with the fixed-reply stakeholder. Its agent calls and outcomes are unchanged.
  Its run records gain the exchange log, the corrective-intervention count and the stakeholder-turn count.
- The roadmap splits row 2.2 into this Docker-free part (2.2a) and the Harbor spikes plus the custom Harbor agent
  (2.2b), which need Docker.

## Capabilities

### New Capabilities
- `methodology-driver`: driving a methodology's headless steps through the agent, routing gates to a stakeholder,
  enforcing the caps, and logging every exchange.

### Modified Capabilities

## Impact

- New: `src/sddbench/driver/` (`backend.py`, `stakeholder.py`, `loop.py`), tests.
- Moved: `src/sddbench/pilot/agent.py` → `src/sddbench/driver/backend.py`. Test imports follow the move.
- Changed:
  - `src/sddbench/pilot/runner.py` delegates its loop to the driver;
  - `src/sddbench/pilot/record.py` gains three fields with defaults, so old records still load;
  - `src/sddbench/schemas/methodology.py` adds the `gate` field to headless steps;
  - the Spec Kit and OpenSpec `meta.yaml` files.
- Dependencies: none new (the HTTP client uses `urllib` from the standard library).

## Out of scope

- The stakeholder service, its hidden briefs and its leakage audit (row 2.5).
- The `api` backend (Agent SDK), the custom Harbor agent and the spikes (row 2.2b).
- Running anything live.

## Assumptions

- **Questions are answered at every step, not only at steps marked `question`.** Any step can end on a question,
  and every arm must get the same channel (protocol §5, "who may ask"). The protocol's four gate actions
  therefore become three step-level actions (continue, approval, review) plus question handling everywhere. This
  is recorded as a deviation in the design.
- **A question is a final message that ends with "?"**, the rule the pilot already uses. Detecting questions asked
  through Claude Code's question tool needs the spike in 2.2b.
- **What gets approved is every file changed since the workspace's first commit.** The stakeholder runs outside
  the container and cannot read the workspace. Each file is capped at 100 KB and the whole set at 400 KB, so
  that a generated lock file or bundle cannot flood the request.
- **The pilot keeps "at most 2 question replies per step".** The protocol has no per-step limit, only the
  60-turn guard. The per-step limit is therefore a driver setting: the pilot sets it to 2, and the protocol
  default is none.
- **Rejected work goes back to the agent as a plain user turn** ("Changes requested: …") in the same session.
  This follows the protocol rule that replies reach the agent as user turns and never through flags.
- **An unreachable stakeholder service ends the run as an infrastructure failure.** The service is part of the
  harness, not the method, so the run is retried later and never scored.
