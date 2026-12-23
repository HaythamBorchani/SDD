"""Stand-in for the Claude Code CLI in tests: replays scripted turns as stream-json.

FAKE_CLAUDE_SCRIPT names a JSON list; call N plays entry N (the last entry repeats). An entry may hold
"result", "subtype", "is_error", "usage", "num_turns", "write" ({path: text}, written in the working
folder) and "tool_uses" ([{name, input}]). FAKE_CLAUDE_LOG receives one JSON line per call.
"""

import json
import os
import sys
from pathlib import Path


def main() -> int:
    argv = sys.argv[1:]
    prompt = sys.stdin.read()
    log = Path(os.environ["FAKE_CLAUDE_LOG"])
    calls = log.read_text(encoding="utf-8").splitlines() if log.exists() else []
    index = len(calls)
    script = json.loads(Path(os.environ["FAKE_CLAUDE_SCRIPT"]).read_text(encoding="utf-8"))
    turn = script[min(index, len(script) - 1)]
    session = argv[argv.index("--resume") + 1] if "--resume" in argv else f"sess-{index + 1}"
    with log.open("a", encoding="utf-8") as fh:
        fh.write(
            json.dumps(
                {
                    "argv": argv,
                    "prompt": prompt,
                    "cwd": os.getcwd(),
                    "session": session,
                    "has_token": bool(os.environ.get("CLAUDE_CODE_OAUTH_TOKEN")),
                    "has_api_key": "ANTHROPIC_API_KEY" in os.environ,
                }
            )
            + "\n"
        )
    for rel, text in turn.get("write", {}).items():
        target = Path(rel)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    model = argv[argv.index("--model") + 1] if "--model" in argv else "unknown"
    events = [
        {
            "type": "system",
            "subtype": "init",
            "session_id": session,
            "model": model,
            "claude_code_version": "0.0.0-fake",
            "cwd": os.getcwd(),
        }
    ]
    for use in turn.get("tool_uses", []):
        events.append(
            {
                "type": "assistant",
                "session_id": session,
                "message": {"content": [{"type": "tool_use", **use}]},
            }
        )
    events.append(
        {
            "type": "result",
            "subtype": turn.get("subtype", "success"),
            "is_error": turn.get("is_error", False),
            "result": turn.get("result", "Done."),
            "session_id": session,
            "num_turns": turn.get("num_turns", 2),
            "duration_ms": 1000,
            "total_cost_usd": 0.01,
            "usage": turn.get(
                "usage",
                {
                    "input_tokens": 1000,
                    "cache_creation_input_tokens": 2000,
                    "cache_read_input_tokens": 30000,
                    "output_tokens": 500,
                },
            ),
        }
    )
    for event in events:
        print(json.dumps(event), flush=True)
    return 1 if turn.get("is_error") else 0


sys.exit(main())
