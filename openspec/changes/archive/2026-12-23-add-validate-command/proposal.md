# Proposal

## Why

Roadmap 2.1. The package and CLI exist since the local pilot (2.1b), but nothing checks a methodology or task
folder as a whole. The install script checks part of `meta.yaml` with hand-written rules. Each pilot loader checks
only the part it reads. A broken folder shows up only when a run reaches it. The tech stack's first architecture
rule says that methodologies and tasks are data validated against schemas. The Harbor harness (2.2) and the
pilot tasks (2.4) will add many folders, so that rule needs a check before they arrive.

## What Changes

- A `sddbench validate` command. It checks every methodology folder and every task folder, prints one line per
  folder (ok, or each problem), and exits non-zero when any folder is invalid. It does not call an agent or Docker.
- Validated schemas for a methodology's `meta.yaml`:
  - the required fields;
  - the upstream pin;
  - prerequisites;
  - install steps (copy, git, run);
  - phases with prompt and gate;
  - the optional headless steps the pilot runs.
  Folder checks: the id matches the folder, copied template files exist, the dossier exists, and the prompt
  sheet has a section for every phase.
- Validated schemas for a benchmark task in Harbor's layout:
  - `task.toml` with `[metadata]` (id matching the folder, project facts), `[agent]` and `[verifier]`
    timeouts, and optional `[environment]` limits;
  - a non-empty `instruction.md`;
  - `environment/Dockerfile`;
  - `tests/test.sh`;
  - for chained tasks, `steps/step-N/` numbered from 1 without gaps, each with its own instruction.
- The pilot task `tasks/todo-due-dates/` becomes a complete Harbor task. It gains an `environment/Dockerfile`
  (Python 3.12 with pytest) and a `tests/test.sh` verifier that writes the hidden-test pass fraction as the reward.
- The pilot's arm and task loaders read the headless steps and `task.toml` through the same models, so the
  pilot and `validate` apply the same rules to them.

## Capabilities

### New Capabilities
- `benchmark-folders`: what makes a methodology folder or a task folder valid, and the command that checks all of
  them.

### Modified Capabilities

## Impact

- New: `src/sddbench/schemas/` (methodology and task models plus folder checks), the `validate` command in
  `src/sddbench/cli.py`, tests, `tasks/todo-due-dates/environment/Dockerfile` and `tasks/todo-due-dates/tests/test.sh`.
- Changed: `src/sddbench/pilot/models.py` builds arms and tasks from the shared schemas. Its error messages and
  behaviour stay the same.
- Unchanged: `methodologies/instantiate.py` stays standalone (stdlib + PyYAML) for people who copy it without the
  package. A test makes sure its checks and the schemas agree on every real folder and on broken examples.
- Dependencies: none new (Pydantic, PyYAML, Typer and tomllib are already used).

## Out of scope

- Building or running the task's Docker image, and running Harbor itself (row 2.2).
- New tasks (row 2.4) and stakeholder briefs (row 2.5). The schema accepts a `stakeholder/` folder but does not
  check what is in it.
- Checking upstream sources for new versions (row 3.4).

## Assumptions

- **The install script keeps its own checks.** Folding it into the package would break `python
  methodologies/instantiate.py` for anyone who copies only the methodologies folder, which the templates promise.
  Divergence is covered by a test instead.
- **Task folders follow Harbor's file names** (`environment/Dockerfile`, `tests/test.sh`, `steps/step-N/`), as
  recorded in `docs/harness/harness-options.md`. Harbor allows a compose file instead of a Dockerfile. We
  require the Dockerfile because every planned task uses one.
- **Unknown keys are errors in `meta.yaml`, but allowed in `task.toml`.** We own `meta.yaml`, so a misspelled key
  should fail. `task.toml` belongs to Harbor, which defines more fields than we read, and rejecting them would
  block valid Harbor options.
- **Project facts are required in `[metadata].facts`.** Every arm receives them, so a task without facts cannot
  be run fairly.
- **The verifier's reward is the pass fraction** (passed / collected, 0 when nothing is collected). The pilot
  scorer uses the same rule, so pilot and Harbor numbers mean the same thing.
- **`validate` takes the methodology and task folders as options** that default to `methodologies/` and `tasks/`,
  like the pilot commands.
