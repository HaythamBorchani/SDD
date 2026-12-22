# AWS AI-DLC: prompt sheet

AI-DLC v2.12.0, Classic profile, for Claude Code or OpenCode. Dossier: [docs/methodologies/aidlc.md](../../docs/methodologies/aidlc.md).

First install the `aidlc` command at the pinned release (macOS/Linux/WSL shown; Windows uses `install.ps1` with `irm … | iex`):

```bash
curl -fsSL https://github.com/awslabs/aidlc-workflows/releases/download/v2.12.0/install.sh | sh
python methodologies/instantiate.py aidlc <your-repo> [--agent opencode]
```

The second line runs `aidlc config --harness claude` (or `opencode`) and `aidlc config --pin 2.12.0` in your repo.
It writes `.claude/` (skill, 14 agents, stages, hooks, `settings.json`), `aidlc/`, `.mcp.json` and `aidlc.settings.json`.
Commit them, then run `aidlc doctor`.

After the first prompt you mostly answer: AI-DLC moves from stage to stage on its own and stops for you at each gate.
Reply in your own words: `approve`, or say what to change. `/aidlc --status` shows where you are.

## 1. Start an intent

> /aidlc classic Tasks get an optional due date; `todo list --overdue` shows tasks whose due date is before today.

**Produces** the intent's record folder, `aidlc-state.md` and the plan with its stage and gate counts.
**You check** the plan, then confirm. It then asks once how you want to answer questions: **Guide me**, **edit the file**, or **chat**.

## 2. Practices Discovery

**Produces** a draft of your team's practices (stack, tests, conventions) and a short interview about the gaps.
**You check** and answer; affirmed rules go to `aidlc/spaces/default/memory/` and later work reads them.

## 3. Requirements Analysis

**Produces** a questions file, each question labelled with a role (`[Product owner]`, `[Developer]`), then `requirements.md`.
**You check** that every answer is yours and the requirements say what you mean. Approve or request changes.

## 4. User Stories

**Produces** `stories.md` and `personas.md` (skipped when nothing is user-facing).
**You check** that every requirement is covered by a story.

## 5. Domain and contract design

**Produces** `components.md`, `decisions.md` (ADRs) and, when Units talk to each other, `contract-summary.md`.
**You check** the components and the decisions. Approve each stage.

## 6. Units and delivery planning

**Produces** `unit-of-work.md` with a dependency graph, `bolt-plan.md`, and a proposed **verification command**.
**You check** that the Units are sensible and that the command really runs your tests (for example `uv run pytest`). Approve both.

## 7. Build each Unit

**Produces** per-Unit design files, then a code plan, then code and tests. The verification command runs at each Unit's checkpoint.
**You check** each code plan (Plan Approval). When it offers **Continue automatically** or **Review each checkpoint**, choose one;
failures always stop for you with retry, skip or abort.

## 8. Build and Test

**Produces** the test results and a quality report across all Units.
**You check** the report and give the final approval.

## Smaller work

> /aidlc express Fix: `todo list --overdue` shows tasks due today.

Express goes straight from requirements to code and tests. `/aidlc bugfix` and `/aidlc poc` are the other light profiles.
