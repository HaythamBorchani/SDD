# Tasks

## 1. Methodology schema

- [x] 1.1 Write tests for the methodology check: every real methodology folder passes, plus one test for each
  problem: unknown key, missing field, unknown install step kind, missing template file, missing dossier, id/folder
  mismatch, phase without a prompt sheet section, first headless step continuing a session, a repeating step
  without an end text. Also a test that `instantiate.validate` and the schema both reject the shared broken
  examples. Run them and confirm they fail because the module does not exist yet.
- [x] 1.2 Implement `src/sddbench/schemas/methodology.py` (models and `check_methodology`) until the tests in 1.1
  pass.

## 2. Task schema and the pilot task's Harbor files

- [x] 2.1 Write tests for the task check: the real pilot task passes, plus one test for each problem: missing
  `tests/test.sh`, missing Dockerfile, empty instruction, missing facts, id/folder mismatch, non-positive timeout,
  a gap in `steps/step-N`, a step without instruction. Also check that unknown Harbor keys are accepted. Add the
  verifier tests: reward 1 on the reference solution, 0 on an empty folder, skipped without `bash`. Confirm they
  fail.
- [x] 2.2 Implement `src/sddbench/schemas/task.py`, and add `tasks/todo-due-dates/environment/Dockerfile` and
  `tasks/todo-due-dates/tests/test.sh`, until the tests in 2.1 pass.

## 3. Validate command and pilot loaders

- [ ] 3.1 Write CLI tests for `sddbench validate`: exit 0 with one ok line per folder on the repository; non-zero
  exit with a line per folder when one methodology is broken (in a copied temp directory); `--methods-dir` and
  `--tasks-dir` are honoured. Confirm they fail.
- [ ] 3.2 Implement `validate_all` and the `validate` command until 3.1 passes.
- [ ] 3.3 Switch `load_arm` and `load_task` in the pilot to the shared schemas. Verify: all existing pilot tests
  pass unchanged.

## 4. Finish

- [ ] 4.1 Run `python -m pytest`, `ruff check .`, `ruff format --check .`, `mypy --strict src` and `uv run sddbench
  validate`; all clean.
- [ ] 4.2 Update `CHANGELOG.md`, mark roadmap row 2.1 done, mention `sddbench validate` in `docs/pilot.md` and the
  hub, and rebuild `docs/index.html`. Verify that the hub builds and links resolve.

## Workflow follow-up

- `openspec archive add-validate-command --yes`, push, open the pull request; the owner merges.
