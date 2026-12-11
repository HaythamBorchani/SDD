# No-spec control: prompt sheet

The baseline: describe the task and let the agent build. Use it to see what a methodology adds.
Dossier: [docs/methodologies/no-spec.md](../../docs/methodologies/no-spec.md).

```bash
python methodologies/instantiate.py no-spec <your-repo> [--agent opencode]
```

Installs only a rules file with project facts.

## 1. Prompt

> Add due dates to tasks. `todo add <title> --due YYYY-MM-DD` stores an optional due date and
> `todo list --overdue` shows tasks that are overdue. You may ask me questions before you start.

## 2. Build

Same session. **You check** the result and answer any questions it asks.
