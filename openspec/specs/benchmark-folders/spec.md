# benchmark-folders Specification

## Purpose

Define what makes a methodology folder or a benchmark task folder valid, and provide one command that checks every
folder before any run uses it.

## Requirements

### Requirement: Validate every benchmark folder with one command

The CLI SHALL provide a validate command that checks every methodology folder and every task folder. It SHALL
print one result line per folder, naming the folder and either "ok" or each problem found, and SHALL exit with a
non-zero code when any folder is invalid. It SHALL NOT start an agent, a container or any paid call.

#### Scenario: All folders are valid

- **WHEN** the validate command runs on the repository's methodology and task folders
- **THEN** it prints an ok line for every methodology and every task and exits with code 0

#### Scenario: One folder is broken

- **WHEN** one methodology folder in the checked set has a problem
- **THEN** the command prints that folder's name with the problem, still prints a line for every other folder,
  and exits with a non-zero code

#### Scenario: Folders elsewhere

- **WHEN** the validate command is given other methodology and task directories
- **THEN** it checks the folders in those directories instead of the defaults

### Requirement: A methodology folder is a complete description

A methodology folder SHALL be valid only when its `meta.yaml` gives every field the methodology templates require
(id, name, dossier, upstream pin, prerequisites, install steps of a known kind, phases with prompt and gate, next
step), its id equals the folder name, and the files it points to exist: the dossier, every template file a copy
step names, and a prompt sheet section for every phase. Unknown keys SHALL be reported as problems.

#### Scenario: A misspelled key

- **WHEN** a `meta.yaml` contains a key the schema does not define
- **THEN** validation reports that key as a problem for that methodology

#### Scenario: A missing template file

- **WHEN** a copy step names a template file that is not in the methodology's template folder
- **THEN** validation reports the missing file

#### Scenario: A phase without a prompt sheet section

- **WHEN** a phase in `meta.yaml` has no matching section in the prompt sheet
- **THEN** validation reports the phase

#### Scenario: The id does not match the folder

- **WHEN** the id in `meta.yaml` differs from the folder name
- **THEN** validation reports both names

### Requirement: Headless steps are checked when present

When a methodology describes headless steps for automated runs, they SHALL form a non-empty list in which each
step has a name and a prompt, the first step starts a new session, and a step that repeats names the text that
ends the loop and a repeat limit of at least one.

#### Scenario: The first headless step continues a session

- **WHEN** the first headless step asks to continue a previous session
- **THEN** validation reports that the first step must start a new session

#### Scenario: A methodology without headless steps

- **WHEN** a methodology has no headless section
- **THEN** it is still valid, and only automated runs refuse it

### Requirement: A task folder follows the Harbor layout

A task folder SHALL be valid only when it has a `task.toml` whose metadata id equals the folder name and which gives
the project facts, positive agent and verifier timeouts, a non-empty `instruction.md`, an `environment/Dockerfile`
and a `tests/test.sh`. When the task is a chain, its `steps/step-N/` folders SHALL be numbered from 1 without gaps,
and each SHALL have a non-empty instruction. Keys in `task.toml` that the schema does not define SHALL be allowed.

#### Scenario: A task without a verifier script

- **WHEN** a task folder has no `tests/test.sh`
- **THEN** validation reports the missing verifier for that task

#### Scenario: A gap in a chain

- **WHEN** a chained task has `steps/step-1/` and `steps/step-3/` but no `steps/step-2/`
- **THEN** validation reports the missing step

#### Scenario: Harbor options we do not read

- **WHEN** `task.toml` contains a Harbor setting the schema does not define
- **THEN** the task is still valid

#### Scenario: A task without project facts

- **WHEN** `task.toml` has no project facts in its metadata
- **THEN** validation reports the missing facts

### Requirement: The verifier reports the pass fraction

Each task's verifier script SHALL run the task's hidden tests against the finished workspace and write the
fraction of collected tests that passed, between 0 and 1, as the run's reward. It SHALL write 0 when no test is
collected.

#### Scenario: A correct workspace

- **WHEN** the pilot task's verifier runs against the task's reference solution
- **THEN** it writes a reward of 1

#### Scenario: An empty workspace

- **WHEN** the pilot task's verifier runs against a workspace with no code
- **THEN** it writes a reward of 0
