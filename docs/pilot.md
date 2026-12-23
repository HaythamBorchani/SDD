# Running the pilot on your Claude Code plan

**What it is:** a Docker-free smoke test. It runs Spec Kit, OpenSpec and the no-spec baseline on one small task on
your machine, scores each run with hidden tests, and gives a table per arm. It checks that the arms run headless
and measures what one run costs. **It is not evidence:** there is no simulated stakeholder (every question gets the
same "approve" reply), only one fully specified task, and no container isolation.
The protocol-grade benchmark comes with roadmap rows 2.1–2.7 ([evaluation protocol](protocol.md)).

## Before the first run (once)

1. **Claude Code CLI** on your PATH: `claude --version` must work in a normal terminal.
2. **Subscription token:** run `claude setup-token` and set the token it prints as `CLAUDE_CODE_OAUTH_TOKEN` in the
   terminal you launch from. The runner removes `ANTHROPIC_API_KEY` from the agent's environment, so your plan is
   used, never the API ([billing decision](decisions/2026-12-11-agent-billing.md)).
3. **uv**, because Spec Kit's installer runs through `uvx`: https://docs.astral.sh/uv/getting-started/installation/
4. **OpenSpec CLI** 2.3.0 (`npm install -g @fission-ai/openspec@2.3.0`). It is already installed on this machine.
5. From the repository root: `uv sync`. Without uv, `python -m sddbench` works with `PYTHONPATH=src`.
6. `uv run sddbench validate`: checks every methodology and task folder against its schema. Run it again after
   editing a `meta.yaml` or a task; the pilot checks only the parts it reads.

## Commands

```bash
# See the plan and the estimated cost; nothing runs:
uv run sddbench pilot run --arm no-spec --task todo-due-dates

# One real run of each arm (start small and check /usage after the first one):
uv run sddbench pilot run --arm no-spec   --task todo-due-dates --live
uv run sddbench pilot run --arm openspec  --task todo-due-dates --live
uv run sddbench pilot run --arm spec-kit  --task todo-due-dates --live

# Then three runs each, and the table:
uv run sddbench pilot run --arm openspec --task todo-due-dates --reps 3 --live
uv run sddbench pilot report
```

Each run prints one line: outcome, hidden tests passed, cost at API prices and wall time. Records go to
`results/pilot/`, the table to `results/reports/pilot.md`.

## Safety

- The agent runs **with permission prompts switched off**, because nobody is there to answer them. It works in a
  fresh temp folder (`%TEMP%\sddbench-pilot\<run>\workspace`), but nothing technically stops it from touching other
  files. Run it on a machine where that risk is acceptable, and look at the printed warning before each batch.
- Web search and web fetch are denied to the agent.
- The hidden tests never enter the workspace. They still sit in this repository on the same disk, so the runner
  scans every transcript: a run whose tool calls name the task folder is marked **contaminated** in its record and
  in the report.
- Each run stops at 60 minutes or US$15 of tokens at API prices (`--wall-cap-min`, `--cost-cap-usd`).

## Reading the report

| Column | Meaning |
|--------|---------|
| Scored runs | Runs that reached scoring; infrastructure failures (usage limit, agent not found, install failure) are counted separately and rerun later |
| Partial credit | Share of the 15 hidden tests passed, mean ± standard deviation |
| Resolved | Runs that passed every hidden test |
| Cost (US$) | Tokens priced with the protocol's sheet, as if on the API; on your plan the real charge is $0 beyond the subscription |
| Interventions | Fixed "approve" replies sent when the agent ended with a question |
| Contaminated | Runs whose transcript touched the task folder; ignore their scores |

Also note, after the first live run, how much of your weekly limit it used (`/usage` in Claude Code). That number
sizes the protocol's Stage 1.
