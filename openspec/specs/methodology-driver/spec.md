# methodology-driver Specification

## Purpose

Drive a methodology's headless steps through the coding agent, route its questions and approval gates to a
simulated stakeholder, enforce the protocol's caps, and log every exchange so that interventions can be counted.

## Requirements

### Requirement: Answer the agent's questions through the stakeholder

When a step's final message asks a question, the driver SHALL send that message to the stakeholder and pass the
stakeholder's answer back to the agent as a user turn in the same session. It SHALL repeat this until the agent
stops asking, a cap is reached, or the configured per-step limit on question replies is used up.

#### Scenario: A step ends with a question

- **WHEN** the agent ends a step with a question
- **THEN** the stakeholder receives the question, its answer is sent to the agent in the same session, and the
  exchange is logged as a question

#### Scenario: Per-step limit

- **WHEN** the per-step limit is 2 and the agent keeps asking
- **THEN** the driver sends two answers and then moves on to the next step

### Requirement: Approval gates go to the stakeholder

When a headless step is marked as an approval gate, the driver SHALL, after the step ends, send the stakeholder
the files changed in the workspace. An approval SHALL move on to the next step. A rejection SHALL be sent to
the agent as a correction in the same session, counted as a corrective intervention, and followed by a new
approval request.

#### Scenario: Approved on the first request

- **WHEN** the stakeholder approves the work at an approval gate
- **THEN** the driver moves on to the next step without another agent call, and logs the approval

#### Scenario: Rejected, then approved

- **WHEN** the stakeholder rejects once with a reason and then approves
- **THEN** the agent receives the reason as a user turn, one corrective intervention is counted, and the run
  continues

#### Scenario: Large files are cut

- **WHEN** a changed file is larger than the per-file limit
- **THEN** the stakeholder receives it shortened, with a note that it was cut

### Requirement: Review gates are logged without a reply

When a headless step is marked as a review gate, the driver SHALL log an exchange of type review and continue
without calling the stakeholder or the agent.

#### Scenario: A review gate

- **WHEN** a step marked as review ends
- **THEN** a review exchange is logged and the next step starts

### Requirement: Stop at the protocol's caps

The driver SHALL end a run with the outcome "cap hit" when the corrective interventions exceed their cap (8 by
default), when the same gate is rejected a third time, or when the stakeholder turns exceed their guard (60 by
default). It SHALL keep the existing wall-time and cost caps. The work done so far is kept for scoring.

#### Scenario: Third rejection at the same gate

- **WHEN** the stakeholder rejects the same approval gate three times
- **THEN** the run ends as a cap hit and the message names the gate

#### Scenario: Corrective cap

- **WHEN** the corrective cap is 1 and a second correction would be needed
- **THEN** the run ends as a cap hit after the first correction

#### Scenario: Stakeholder turn guard

- **WHEN** the stakeholder-turn guard is 3 and the agent keeps asking questions
- **THEN** the run ends as a cap hit after the third stakeholder turn

### Requirement: Stakeholder service over HTTP

The driver SHALL be able to reach a stakeholder service over HTTP: it posts the gate request as JSON and reads
the reply as JSON. If the service cannot be reached, or returns an error or an unreadable reply, the run SHALL
end as an infrastructure failure.

#### Scenario: A running service

- **WHEN** a stakeholder service answers a question request
- **THEN** the agent receives the service's answer

#### Scenario: The service is down

- **WHEN** the stakeholder service cannot be reached
- **THEN** the run ends as an infrastructure failure naming the service address

### Requirement: Every exchange is recorded

Each run's record SHALL list every stakeholder exchange: the step, the gate kind, the agent's message
(shortened), the verdict, the reply, and any fact ids and reason the reply carries. The record SHALL also give the
number of corrective interventions and of stakeholder turns. Records written before these fields existed SHALL
still load.

#### Scenario: Exchanges in the pilot record

- **WHEN** a pilot run answers one question
- **THEN** its record lists one question exchange, and shows one stakeholder turn and no corrective intervention

#### Scenario: An old record

- **WHEN** a run record without the exchange fields is read
- **THEN** it loads with an empty exchange list and zero counts
