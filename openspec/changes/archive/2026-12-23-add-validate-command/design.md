# Design

## Context

- `methodologies/instantiate.py` checks `meta.yaml` with hand-written rules (`validate()`). It must stay standalone
  (stdlib + PyYAML; a test enforces that).
- `src/sddbench/pilot/models.py` reads only the `headless` section of `meta.yaml` and the keys of `task.toml` it
  needs. It raises `PilotError` with messages that the pilot tests match.
- `tests/test_methodology_folders.py` already checks every methodology through `instantiate.validate`.
- Harbor's task layout is recorded in `docs/harness/harness-options.md`: `task.toml`, `instruction.md`,
  `environment/` (Dockerfile), `tests/test.sh` writing `/logs/verifier/reward.txt`, and `steps/step-N/`.
- Docker is not installed on the development machine yet. Nothing here may need it.

## Goals / Non-Goals

**Goals:**
- One schema module per folder kind, used by both `sddbench validate` and the pilot loaders.
- Every problem in a folder is reported in one pass, not just the first one.
- A verifier script for the pilot task that can be exercised on the host in tests.

**Non-Goals:**
- Replacing `instantiate.validate`, or changing what the install script accepts.
- Building the task image or running Harbor.

## Decisions

1. **Layout: `src/sddbench/schemas/`.**
   - `methodology.py` holds the Pydantic models for `meta.yaml` and `check_methodology(folder) -> list[str]`.
   - `task.py` holds the models for `task.toml` and `check_task(folder) -> list[str]`.
   - `__init__.py` has `validate_all(methods_dir, tasks_dir)`, which returns one result per folder.

   Problems are plain strings, so the CLI prints them as they are and tests compare them directly. *Alternative:*
   a single `models.py` next to the pilot. Rejected, because the Harbor agent (2.2) needs the same schemas, and
   the pilot is only one of their users.
2. **Install steps are one model with three optional bodies** (`copy`, `git`, `run`) plus `agents`, and a
   validator demands exactly one body. This mirrors the YAML (`- copy: {...}`) without a custom discriminator.
   *Alternative:* a tagged union with a `kind` field. Rejected, because every existing `meta.yaml` would have to
   be rewritten.
3. **Strictness.** `meta.yaml` models use `extra="forbid"`, because a misspelled key in our own file is a bug.
   `task.toml` models use `extra="allow"`, because Harbor defines many settings we don't read (resources,
   network, env) and new Harbor versions add more.
4. **Error text.** Pydantic errors are flattened to `"<dotted.path>: <message>"`, for example
   `install.2.copy.from: Field required`. Folder checks (id vs folder name, template files, dossier, prompt sheet,
   Harbor files, step numbering) run only after the model parses, and add their own sentences.
5. **Prompt sheet rule.** A phase matches a `## ` heading that contains its name, ignoring case. This is the same
   rule the existing folder test uses, so no prompt sheet needs editing.
6. **Pilot loaders reuse the schemas.** `load_arm` parses the `headless` section with the shared headless
   model, which includes the first-step rule, and keeps its existing messages ("has no headless steps", "invalid
   headless steps", "first step"). It does not parse the whole file strictly. The pilot tests build arms from
   minimal `meta.yaml` files, and rejecting those would weaken existing tests. A full check is `sddbench
   validate`'s job.
   `load_task` parses `task.toml` with the task model, but keeps its own lighter folder check (`instruction.md`,
   `tests/`), so a run is not blocked on a missing Dockerfile it does not use.
7. **The verifier script is parameterized.** `tests/test.sh` reads `TESTS_DIR` (default `/tests`), `APP_DIR`
   (default `/app`), `LOGS_DIR` (default `/logs/verifier`) and `PYTHON` (default `python`). In Harbor the
   defaults apply. A test runs the script on the host with Git Bash against the reference solution and an empty
   folder, and is skipped when `bash` is not available. The script runs pytest with a JUnit report and computes
   passed / tests from it. Running pytest on its own would only give pass/fail, but protocol §6 scores the
   pass rate.
8. **Dockerfile**: `python:3.12-slim` with `pytest` and `git`, `WORKDIR /app`. That is enough for the pilot task.
   The methodology tools (Node, the OpenSpec CLI, `uv`, Spec Kit) are baked in by row 2.3, not here.
9. **The two validators must agree.** A test feeds the same broken `meta.yaml` examples (missing field, unknown
   step kind, missing template file) to both `instantiate.validate` and `check_methodology`, and requires both to
   reject each one. Both must also accept every real methodology folder. The schema is stricter (unknown keys,
   prompt sheet), so the reverse is not required.

## Risks / Trade-offs

- [Two validators drift apart] → The agreement test above; the schema is the stricter of the two.
- [Harbor's real task schema differs from our notes] → Harbor-owned sections stay permissive. Row 2.2's spike
  runs a real Harbor job and tightens the schema if needed.
- [Git Bash path handling on Windows] → The test passes absolute paths through environment variables (not
  arguments), and is skipped when `bash` cannot be found.
- [The pilot can still run an arm whose `meta.yaml` fails `validate` outside the headless section] → `docs/pilot.md`
  tells the owner to run `sddbench validate` first. Strict loading in the pilot would break its minimal test
  fixtures.
