"""One headless Claude Code call: prompt in, parsed result and transcript out."""

from __future__ import annotations

import json
import logging
import os
import shutil
import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from sddbench.driver.errors import DriverError

log = logging.getLogger(__name__)

DENIED_TOOLS = ["WebSearch", "WebFetch"]


class AgentStartError(DriverError):
    """The agent executable could not be started."""


@dataclass
class Usage:
    input: int = 0
    cache_write: int = 0
    cache_read: int = 0
    output: int = 0

    def add(self, other: Usage) -> None:
        self.input += other.input
        self.cache_write += other.cache_write
        self.cache_read += other.cache_read
        self.output += other.output


@dataclass
class AgentResult:
    session_id: str
    text: str
    is_error: bool
    subtype: str
    num_turns: int
    duration_ms: int
    transcript: Path
    usage: Usage = field(default_factory=Usage)
    model: str = ""
    agent_version: str = ""
    reported_cost_usd: float | None = None


def _resolve(command: list[str]) -> list[str]:
    # Windows needs the full path to npm's .cmd shims.
    exe = shutil.which(command[0])
    if exe is None and not Path(command[0]).exists():
        raise AgentStartError(f"cannot start the agent: '{command[0]}' is not on PATH")
    return [exe or command[0], *command[1:]]


def _usage(raw: dict[str, Any]) -> Usage:
    return Usage(
        input=int(raw.get("input_tokens") or 0),
        cache_write=int(raw.get("cache_creation_input_tokens") or 0),
        cache_read=int(raw.get("cache_read_input_tokens") or 0),
        output=int(raw.get("output_tokens") or 0),
    )


def call_agent(
    command: list[str],
    *,
    prompt: str,
    cwd: Path,
    transcript: Path,
    model: str,
    max_turns: int,
    timeout: float,
    resume: str | None = None,
    token: str | None = None,
) -> AgentResult:
    """Run one `claude -p` call in `cwd`, keep its stream-json lines in `transcript`, and parse the result."""
    argv = [
        *_resolve(command),
        "-p",
        "--output-format",
        "stream-json",
        "--verbose",
        "--model",
        model,
        "--dangerously-skip-permissions",
        "--max-turns",
        str(max_turns),
        "--disallowedTools",
        *DENIED_TOOLS,
    ]
    if resume:
        argv += ["--resume", resume]
    env = {k: v for k, v in os.environ.items() if k != "ANTHROPIC_API_KEY"}
    if token:
        env["CLAUDE_CODE_OAUTH_TOKEN"] = token
    transcript.parent.mkdir(parents=True, exist_ok=True)
    log.info("agent call in %s (resume=%s)", cwd, resume)
    try:
        done = subprocess.run(
            argv,
            input=prompt,
            cwd=cwd,
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
        )
        stdout, stderr = done.stdout, done.stderr
        timed_out = False
    except FileNotFoundError as exc:
        raise AgentStartError(f"cannot start the agent: {exc}") from exc
    except subprocess.TimeoutExpired as exc:
        stdout = exc.stdout if isinstance(exc.stdout, str) else (exc.stdout or b"").decode("utf-8", "replace")
        stderr, timed_out = "", True
    transcript.write_text(stdout, encoding="utf-8")

    result = AgentResult(
        session_id=resume or "",
        text="",
        is_error=True,
        subtype="timeout" if timed_out else "no_result",
        num_turns=0,
        duration_ms=0,
        transcript=transcript,
    )
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(event, dict):
            continue
        if event.get("type") == "system" and event.get("subtype") == "init":
            result.session_id = str(event.get("session_id") or result.session_id)
            result.model = str(event.get("model") or "")
            result.agent_version = str(event.get("claude_code_version") or "")
        elif event.get("type") == "result" and not timed_out:
            result.session_id = str(event.get("session_id") or result.session_id)
            result.text = str(event.get("result") or "")
            result.is_error = bool(event.get("is_error"))
            result.subtype = str(event.get("subtype") or "")
            result.num_turns = int(event.get("num_turns") or 0)
            result.duration_ms = int(event.get("duration_ms") or 0)
            result.usage = _usage(event.get("usage") or {})
            cost = event.get("total_cost_usd")
            result.reported_cost_usd = float(cost) if cost is not None else None
    if result.subtype == "no_result" and stderr.strip():
        result.text = stderr.strip()[-2000:]
    return result
