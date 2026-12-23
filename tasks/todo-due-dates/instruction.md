# Todo list with due dates

Build a small command-line todo list. People add tasks, optionally with a due date, mark them done, and list
them, including a view of what is overdue.

## Contract

The program is a Python package named `todo` at the repository root, run as `python -m todo <command>`.
It uses only the Python standard library.

- **Storage:** tasks are kept in a JSON file. Its path comes from the environment variable `TODO_FILE`;
  when it is not set, use `todo.json` in the current folder. A missing file means no tasks yet.
- **Today:** the environment variable `TODO_TODAY` (format `YYYY-MM-DD`) sets today's date; when it is not
  set, use the system date.

Commands, their output on standard output, and exit codes:

| Command | Output | Exit code |
|---------|--------|-----------|
| `add <title> [--due YYYY-MM-DD]` | `Added <id>: <title>` | 0 |
| `list [--all] [--overdue]` | One line per task, or `No tasks.` when there is none to show | 0 |
| `done <id>` | `Done <id>: <title>` | 0 |

- Ids are whole numbers starting at 1, increasing by one with each task added.
- A list line is `<id> [ ] <title>` for an open task and `<id> [x] <title>` for a done one, followed by
  ` (due YYYY-MM-DD)` when the task has a due date. Lines are sorted by id.
- `list` shows open tasks only; `list --all` shows done tasks too.
- `list --overdue` shows open tasks whose due date is before today. A task due today is not overdue.
- An invalid due date (not a real calendar date in `YYYY-MM-DD` form) or an empty title prints an error on
  standard error, stores nothing, and exits with code 2.
- `done` with an id that does not exist prints an error on standard error and exits with code 1.
