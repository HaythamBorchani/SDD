# Design

## Context

The repo has no harness code yet: no `pyproject.toml`, no `src/`, no `tasks/`. `methodologies/instantiate.py`
installs any arm into a folder (stdlib + PyYAML). The development machine runs Windows 11 with Python 3.11,
Typer 0.9, Pydantic 2 and PyYAML, and has no `uv`, Docker or `claude` on PATH. The owner's billing decision
(2026-12-11) fixes the `plan` backend: `claude -p` with streamed JSON, `CLAUDE_CODE_OAUTH_TOKEN` set and
`ANTHROPIC_API_KEY` removed, never `--bare`.

## Goals / Non-Goals

**Goals:** a first live run the owner can launch with one command; records that the later harness and report can
reuse; tests that need no agent, network or Docker.

**Non-Goals:** container isolation, the stakeholder, statistics beyond mean ± sd, parallel runs.

## Decisions

1. **Package layout.** `src/sddbench/` with `cli.py` (Typer app, `pilot` sub-app), `pilot/` holding `models.py`
   (Pydantic: task, headless steps, run record), `agent.py` (one `claude -p` call → parsed result),
   `runner.py` (workspace, steps, gates, caps), `scoring.py` (hidden tests, contamination scan), `report.py`,
   and `prices.py` (the protocol's price sheet). `__main__.py` lets `python -m sddbench` work without `uv`.
   - *Alternative:* a single script. Rejected: row 2.1 builds on this package, and the record model is shared.
2. **Agent call.** `claude -p <prompt> --output-format stream-json --verbose --model <m>
   --dangerously-skip-permissions --disallowedTools WebSearch WebFetch --max-turns <n> [--resume <session>]`,
   run with the workspace as working directory. The runner keeps the JSONL lines as the transcript and reads the
   final `result` event (session id, turns, duration, usage, result text, error subtype) plus the `system` init
   event (model, Claude Code version). The executable is a parameter (`--claude-bin`, default `claude`) so tests
   point it at the fake.
   - Permissions are skipped because nobody is there to approve tool calls; the workspace is the only folder the
     run is meant to touch (see Risks).
3. **Headless steps as data.** `meta.yaml` gains an optional `headless` section:
   `steps: [{name, prompt, session: new|continue, repeat_until?, max_repeats?}]`, with `{brief}` and `{facts}`
   placeholders. The existing `phases` section stays the human prompt sheet; `instantiate.py` ignores the new key.
   Spec Kit: constitution, specify, clarify, plan, tasks, analyze, implement, then converge repeated until
   "Converged", at most 3 times. OpenSpec: propose, apply (continue), archive with the CLI. No-spec: the brief.
   - *Alternative:* steps hard-coded per arm. Rejected by architecture rule 1 (data, not code).
4. **Gate detection.** A step "asks" when its final result text, stripped, ends with `?`. The rule is simple and
   arm-neutral, and the fixed reply is harmless when sent needlessly. At most 2 replies per step.
   - *Alternative:* an LLM classifier. Rejected: it costs calls and adds a second model's judgement.
5. **Workspace.** `tempfile.mkdtemp(prefix="sddbench-pilot-")` under the system temp folder. Steps: write
   `BRIEF.md` (the visible instruction), install the arm by calling `instantiate.main([arm, ws, "--force"])`,
   then `git init`, add all, commit. The run directory beside it holds `transcripts/` and `score/`.
6. **Scoring.** `shutil.copytree(workspace, score)`, copy `tasks/<t>/tests/` into `score/.hidden_tests/`, run
   `sys.executable -m pytest .hidden_tests -q -p no:cacheprovider --junitxml=<file>` in `score/` with a timeout,
   parse the JUnit counts. Tests and errors both count as failed; skipped ones do not count.
7. **Contamination scan.** Look in every `tool_use` input of the transcripts for the task folder's absolute path,
   its POSIX form, or the relative `tasks/<task-id>/` path. Any hit marks the run contaminated.
8. **Outcomes.** `infra_failure` when the binary cannot start, or the result text or error mentions a usage or
   rate limit; `cap_hit` when wall time or computed cost passes its cap (defaults 60 min and US$15 from the
   protocol); `agent_error` when a result has an error subtype; otherwise `completed`.
9. **Records.** `results/pilot/<run_id>.json`, `run_id = <utc timestamp>-<arm>-<task>-r<rep>`. Results are
   git-ignored. The runner's git commit is recorded so every record can be traced to code.
10. **Pilot task in Harbor layout.** `tasks/todo-due-dates/` with `task.toml` (id, timeouts, `[metadata]` facts),
    `instruction.md`, `tests/` and `solution/`. Python's stdlib `tomllib` reads it. The contract is a stdlib-only
    CLI, `python -m todo`, with the store file and "today" set by environment variables so tests are
    deterministic.
11. **Estimate before a run.** The planning estimate from protocol §10 (3 M input with 90% cache reads, 150 k
    output, ×1.4 for method arms) priced with the sheet. It is printed by every invocation, live or not.

## Risks / Trade-offs

- [The agent runs with permissions skipped on the owner's machine] → workspace in a temp folder, `--live`
  required, the CLI prints a warning naming the risk before the first call; the owner launches each batch.
- [The agent could read the hidden tests from the repo by path] → contamination scan flags it; such runs are
  reported separately. Full prevention waits for containers.
- [Streamed-JSON field names may differ in the owner's Claude Code version] → the parser tolerates missing fields
  and records raw lines; Stage 0's first live run validates it.
- [Spec Kit needs `uvx`] → its installer fails fast through `instantiate.py`'s prerequisite check; recorded as an
  infrastructure failure, not scored.
- [Python 3.11 vs 3.12] → code avoids 3.12-only syntax.

## Open Questions

- Which Claude Code version the owner installs; recorded per run, nothing depends on it.
