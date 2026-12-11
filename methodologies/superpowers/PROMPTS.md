# Superpowers: prompt sheet

Skills trigger on their own: you describe the work and answer at the gates.
Dossier: [docs/methodologies/superpowers.md](../../docs/methodologies/superpowers.md).

```bash
python methodologies/instantiate.py superpowers <your-repo> [--agent opencode]
```

Fetches all skills from obra/superpowers at `v7.0.2` (MIT) and a rules file that loads `using-superpowers`.
Upstream's preferred route in Claude Code is the plugin:
`/plugin marketplace add obra/superpowers-marketplace` then `/plugin install superpowers@superpowers-marketplace`.

## 1. Brainstorm

> I want tasks to have an optional due date and `todo list --overdue` to show late tasks.

**Produces** questions, then a design document. **You check**: answer, then sign off the design.

## 2. Worktree

Automatic (`using-git-worktrees`). **You check** that the test baseline passes.

## 3. Write plan

Automatic (`writing-plans`): `docs/superpowers/plans/YYYY-MM-DD-<feature>.md`. **You check**: read it.

## 4. Execute tasks

> Go. Use subagent-driven development.

**Produces** one commit per task, red → green.

## 5. Review between tasks

Automatic (`requesting-code-review`). **You check** critical findings are fixed before it continues.

## 6. Finish

Automatic (`finishing-a-development-branch`). **You check**: choose merge, PR, keep or discard.
