import argparse
import datetime as dt
import json
import os
import sys
from pathlib import Path


def store_path() -> Path:
    return Path(os.environ.get("TODO_FILE", "todo.json"))


def today() -> dt.date:
    value = os.environ.get("TODO_TODAY")
    return dt.date.fromisoformat(value) if value else dt.date.today()


def load() -> dict:
    path = store_path()
    if not path.exists():
        return {"next_id": 1, "tasks": []}
    return json.loads(path.read_text(encoding="utf-8"))


def save(data: dict) -> None:
    store_path().write_text(json.dumps(data, indent=2), encoding="utf-8")


def parse_due(text: str) -> str:
    try:
        if len(text) != 10:
            raise ValueError
        return dt.date.fromisoformat(text).isoformat()
    except ValueError:
        raise SystemExit(f"error: invalid due date '{text}', expected YYYY-MM-DD") from None


def line(task: dict) -> str:
    mark = "x" if task["done"] else " "
    due = f" (due {task['due']})" if task["due"] else ""
    return f"{task['id']} [{mark}] {task['title']}{due}"


def main() -> int:
    parser = argparse.ArgumentParser(prog="todo")
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add")
    add.add_argument("title")
    add.add_argument("--due")
    lst = sub.add_parser("list")
    lst.add_argument("--all", action="store_true")
    lst.add_argument("--overdue", action="store_true")
    done = sub.add_parser("done")
    done.add_argument("id", type=int)
    args = parser.parse_args()

    data = load()
    if args.command == "add":
        if not args.title.strip():
            print("error: the title is empty", file=sys.stderr)
            return 2
        try:
            due = parse_due(args.due) if args.due else None
        except SystemExit as exc:
            print(exc, file=sys.stderr)
            return 2
        task = {"id": data["next_id"], "title": args.title, "due": due, "done": False}
        data["tasks"].append(task)
        data["next_id"] += 1
        save(data)
        print(f"Added {task['id']}: {task['title']}")
    elif args.command == "list":
        tasks = sorted(data["tasks"], key=lambda t: t["id"])
        if not args.all:
            tasks = [t for t in tasks if not t["done"]]
        if args.overdue:
            now = today().isoformat()
            tasks = [t for t in tasks if not t["done"] and t["due"] and t["due"] < now]
        print("\n".join(line(t) for t in tasks) if tasks else "No tasks.")
    else:
        for task in data["tasks"]:
            if task["id"] == args.id:
                task["done"] = True
                save(data)
                print(f"Done {task['id']}: {task['title']}")
                return 0
        print(f"error: no task with id {args.id}", file=sys.stderr)
        return 1
    return 0


sys.exit(main())
