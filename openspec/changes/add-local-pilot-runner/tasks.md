# Tasks

## 1. Package skeleton

- [x] 1.1 Add `pyproject.toml` (package `sddbench`, Typer/Pydantic/PyYAML, pytest `pythonpath = ["src"]`, ruff and mypy settings), `src/sddbench/__init__.py`, `__main__.py` and an empty Typer app; verify `python -m sddbench --help` prints the `pilot` group
- [x] 1.2 Git-ignore `results/` except `results/reports/`; verify with `git check-ignore results/pilot/x.json`

## 2. Pilot task

- [x] 2.1 Write a test that runs the task's hidden tests against its reference solution and expects all to pass; run it and confirm it fails because the task does not exist
- [x] 2.2 Add `tasks/todo-due-dates/` (`task.toml` with facts and timeouts, `instruction.md` with the fixed CLI contract, `tests/` hidden black-box tests, `solution/todo/`); verify the test from 2.1 passes
- [x] 2.3 Write a test that loads the task through the task model and rejects a task folder missing `instruction.md`; implement the task model and verify it passes

## 3. Headless steps as data

- [x] 3.1 Write tests: each pilot arm's `meta.yaml` loads into the headless-steps model; placeholders render with brief and facts; an arm without a `headless` section is reported as not runnable; `instantiate.py` still validates the edited files. Confirm they fail
- [x] 3.2 Add the headless model and the `headless` sections for spec-kit, openspec and no-spec; verify the tests pass and the existing methodology tests still pass

## 4. Agent call and fake agent

- [ ] 4.1 Add `tests/fixtures/fake_claude.py` (emits recorded stream-json, can write files, ask a question, report a usage limit or an error, and logs its argv and environment) and tests for the agent call: argument list, resume flag, token passed and API key removed, transcript kept, result parsed, missing binary reported. Confirm they fail
- [ ] 4.2 Implement the agent call; verify the tests pass

## 5. Runner, gates, caps and outcomes

- [ ] 5.1 Write runner tests with the fake agent: steps in order with the right sessions; capped repeat loop; fixed gate reply sent and counted, at most twice per step; cost cap stops further steps; usage limit gives infrastructure failure; workspace holds the brief and installed arm but no hidden file. Confirm they fail
- [ ] 5.2 Implement the workspace setup, step loop, gate replies, caps and outcome classes, plus the price sheet; verify the tests pass

## 6. Scoring, contamination and records

- [ ] 6.1 Write tests: scoring a copy of a workspace with a partial solution gives the right passed/total and leaves the workspace unchanged; a transcript naming the task's test folder marks the run contaminated; a completed run writes a record with every required field. Confirm they fail
- [ ] 6.2 Implement scoring, the contamination scan and the run record; verify the tests pass

## 7. CLI and report

- [ ] 7.1 Write CLI tests: without `--live` the plan and estimate are printed and no agent starts; an unknown arm or task exits non-zero with one line; `pilot report` over three completed runs and one infrastructure failure shows n = 3 and the failure count. Confirm they fail
- [ ] 7.2 Implement `pilot run` and `pilot report` (Markdown table to stdout and `results/reports/pilot.md`); verify the tests pass
- [ ] 7.3 Document the pilot in `docs/pilot.md` (owner prerequisites, the commands, safety notes, how to read the report) and link it from the hub; verify the hub page builds

## 8. Integration and wrap-up

- [ ] 8.1 Run the full suite (`python -m pytest`), `ruff check`, `ruff format --check` and `mypy --strict src`; all clean
- [ ] 8.2 Update `CHANGELOG.md` and mark roadmap row 2.1b `done`; verify `python docs/build_docs.py` builds the hub

## Workflow follow-up

- `openspec validate add-local-pilot-runner --strict`, then `openspec archive add-local-pilot-runner --yes`.
- Push and open the pull request linking the change folder and the hub.
