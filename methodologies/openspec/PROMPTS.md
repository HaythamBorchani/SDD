# OpenSpec: prompt sheet

Each change is a folder (proposal, delta specs, design, tasks). Archiving merges its deltas into living specs.
Dossier: [docs/methodologies/openspec.md](../../docs/methodologies/openspec.md).

```bash
npm install -g @fission-ai/openspec@2.3.0
python methodologies/instantiate.py openspec <your-repo> [--agent opencode]
```

Runs `openspec init --scope project --profile core` with telemetry off. Then put your project facts under
`context:` in `openspec/config.yaml`. On an existing codebase, leave `openspec/specs/` empty; it grows with
each change.

## 1. Explore (optional)

> /openspec-explore Should due dates be dates or datetimes?

## 2. Propose

> /openspec-propose Tasks get an optional due date; `todo list --overdue` shows late tasks.

**Produces** `openspec/changes/<id>/` (proposal, specs, design, tasks).

## 3. Validate

```bash
openspec validate <id> --strict
```

**You check**: read the proposal, delta specs and tasks.

## 4. Apply

> /openspec-apply-change <id>

**Produces** code and ticked tasks. **You check** the tests and the diff.

## 5. Archive

> /openspec-archive-change <id>

(or `openspec archive <id> --yes`). Deltas merge into `openspec/specs/`.

**Autonomous variant** (how SDD Bench itself is developed): tell the agent to propose, validate, apply and
archive without stopping, recording every assumption in the proposal, and to open a PR for you to review.
