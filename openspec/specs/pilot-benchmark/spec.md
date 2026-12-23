# pilot-benchmark Specification

## Purpose

Run a spec-driven methodology arm on a pilot task on the owner's machine, score the result with hidden tests the
agent never sees, and report results per arm, as a smoke test before the containerised harness exists.

## Requirements

### Requirement: Live runs are opt-in

A pilot run SHALL start the agent only when the user passes an explicit live flag. Without it, the command SHALL
print what it would do (arm, task, repetitions, the model, and the estimated token cost from the price sheet)
and exit without calling the agent.

#### Scenario: Run without the live flag

- **WHEN** the user runs a pilot without the live flag
- **THEN** the command prints the plan and estimated cost, starts no agent process and writes no run record

#### Scenario: Unknown arm or task

- **WHEN** the user names an arm with no headless steps or a task that does not exist
- **THEN** the command exits non-zero with a one-line message naming the problem

### Requirement: Fresh workspace outside the repository

Each run SHALL use a new temporary workspace outside the repository. The workspace SHALL hold the task's visible
brief and the arm installed at its pinned version, under its own git repository, and SHALL NOT hold the task's
hidden tests or reference solution.

#### Scenario: Hidden files stay out of the workspace

- **WHEN** a run's workspace has been prepared
- **THEN** it contains the arm's installed files and the brief, and no file from the task's hidden tests or
  reference solution

### Requirement: Arms are driven from their methodology data

The runner SHALL read an arm's ordered headless steps from its methodology description. Each step has a prompt,
which may contain the task brief and project facts, and runs either in a new agent session or by continuing the
previous one. A step may repeat until the agent's reply matches a pattern, up to a stated maximum. Every agent
call SHALL use the fixed model, deny web search and web fetch, and authenticate with the owner's subscription
token, never with an API key.

#### Scenario: Steps run in order with the right sessions

- **WHEN** an arm with three steps runs, the second continuing the first's session
- **THEN** the agent is called three times in order, the second call resumes the first call's session, and the
  third starts a new one

#### Scenario: A capped repeat loop

- **WHEN** a repeat step's pattern never matches
- **THEN** the step runs exactly its maximum number of times and the run continues

#### Scenario: API key is not used

- **WHEN** the environment holds an API key and a subscription token
- **THEN** the agent process receives the token and does not receive the API key

### Requirement: One fixed gate reply

When a step's final message asks the user something, the runner SHALL answer with one fixed approval reply in the
same session, at most twice per step, and SHALL count each reply as an intervention. The reply is the same for
every arm.

#### Scenario: The agent asks for approval

- **WHEN** a step ends with a question
- **THEN** the runner sends the fixed reply in the same session and records one intervention

### Requirement: Caps and outcome classes

The runner SHALL stop a run when its wall time or its token cost (computed from tokens with the price sheet)
exceeds the cap. Every run SHALL end in one outcome: completed, cap hit, agent error, or infrastructure failure.
A run stopped by a usage limit or by an agent process that cannot start SHALL be an infrastructure failure.

#### Scenario: Cost cap reached

- **WHEN** the computed cost after a step exceeds the cost cap
- **THEN** no further step runs, the outcome is cap hit, and the workspace is still scored

#### Scenario: Usage limit reached

- **WHEN** the agent reports that a usage limit was reached
- **THEN** the outcome is infrastructure failure and the run is excluded from the report

### Requirement: Scoring with hidden tests after the agent finishes

After the agent stops, the runner SHALL copy the workspace to a separate scoring folder, add the task's hidden
tests there, run them, and record how many passed out of how many. The workspace itself SHALL stay unchanged.

#### Scenario: Partial pass

- **WHEN** the agent's code passes 7 of 10 hidden tests
- **THEN** the record shows 7 passed of 10, partial credit 0.7, not resolved

### Requirement: Contamination is flagged

The runner SHALL scan the run's transcripts for any tool call that names the task's folder in the repository and
SHALL mark such a run as contaminated.

#### Scenario: Agent reads the hidden tests

- **WHEN** a transcript shows a tool call reading a file under the task's hidden test folder
- **THEN** the run record is marked contaminated

### Requirement: One record per run

Each run SHALL write one JSON record holding: arm, task, repetition, outcome, start time and wall time, per-call
token usage and session ids, total tokens, computed cost, turns, interventions, hidden-test results, the
contamination flag, the agent and model versions, the arm's pinned version, and the paths to the transcripts and
the workspace.

#### Scenario: Record after a completed run

- **WHEN** a run completes
- **THEN** a record with all the listed fields exists in the pilot results folder

### Requirement: Report per arm

The report command SHALL read every pilot run record and print, per arm and task, the number of scored runs and
the mean and standard deviation of partial credit, cost, wall time, turns and interventions, plus the resolved
count and the contaminated count. Infrastructure failures SHALL be counted but not scored.

#### Scenario: Report over mixed runs

- **WHEN** an arm has three completed runs and one infrastructure failure
- **THEN** its row shows n = 3, the means and standard deviations over those three, and one infrastructure failure

### Requirement: A pilot task with a fixed contract

The repository SHALL hold at least one pilot task with a visible brief that fixes the external contract, the
project facts, hidden black-box tests that use only that contract, and a reference solution.

#### Scenario: Hidden tests pass on the reference solution

- **WHEN** the hidden tests run against the reference solution
- **THEN** all of them pass
