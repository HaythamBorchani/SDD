from pathlib import Path

import pytest

from sddbench.driver.backend import AgentStartError, call_agent


def call(command, tmp_path: Path, **kwargs):
    work = tmp_path / "ws"
    work.mkdir(exist_ok=True)
    options = {
        "prompt": "Build it.\nLine two.",
        "cwd": work,
        "transcript": tmp_path / "t" / "1.jsonl",
        "model": "claude-opus-5-5",
        "max_turns": 50,
        "timeout": 60.0,
    }
    options.update(kwargs)
    return call_agent(command, **options)


def test_agent_runs_headless_with_streamed_json_the_model_and_web_tools_denied(fake_agent, tmp_path) -> None:
    command, _, read_log = fake_agent
    call(command, tmp_path)
    argv = read_log()[0]["argv"]
    assert argv[:1] == ["-p"]
    assert argv[argv.index("--output-format") + 1] == "stream-json"
    assert argv[argv.index("--model") + 1] == "claude-opus-5-5"
    assert "--dangerously-skip-permissions" in argv
    assert {"WebSearch", "WebFetch"} <= set(argv[argv.index("--disallowedTools") + 1 :])
    assert "--resume" not in argv


def test_prompt_is_sent_on_standard_input(fake_agent, tmp_path) -> None:
    command, _, read_log = fake_agent
    call(command, tmp_path)
    assert read_log()[0]["prompt"] == "Build it.\nLine two."


def test_resume_continues_the_given_session(fake_agent, tmp_path) -> None:
    command, _, read_log = fake_agent
    result = call(command, tmp_path, resume="sess-42")
    assert read_log()[0]["argv"][-2:] == ["--resume", "sess-42"]
    assert result.session_id == "sess-42"


def test_token_is_passed_and_api_key_removed(fake_agent, tmp_path, monkeypatch) -> None:
    command, _, read_log = fake_agent
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-should-not-be-used")
    call(command, tmp_path, token="oauth-token")
    entry = read_log()[0]
    assert entry["has_token"] is True
    assert entry["has_api_key"] is False


def test_result_is_parsed_and_transcript_kept(fake_agent, tmp_path) -> None:
    command, set_script, _ = fake_agent
    set_script(
        [
            {
                "result": "All done.",
                "num_turns": 7,
                "usage": {
                    "input_tokens": 10,
                    "cache_creation_input_tokens": 20,
                    "cache_read_input_tokens": 30,
                    "output_tokens": 40,
                },
            }
        ]
    )
    result = call(command, tmp_path)
    assert result.text == "All done."
    assert result.num_turns == 7
    assert (result.usage.input, result.usage.cache_write, result.usage.cache_read, result.usage.output) == (
        10,
        20,
        30,
        40,
    )
    assert result.model == "claude-opus-5-5"
    assert result.agent_version == "0.0.0-fake"
    assert not result.is_error
    assert len(result.transcript.read_text(encoding="utf-8").splitlines()) == 2


def test_error_result_is_reported(fake_agent, tmp_path) -> None:
    command, set_script, _ = fake_agent
    set_script([{"is_error": True, "subtype": "error_during_execution", "result": "boom"}])
    result = call(command, tmp_path)
    assert result.is_error
    assert result.subtype == "error_during_execution"


def test_missing_agent_binary_is_reported(tmp_path) -> None:
    with pytest.raises(AgentStartError, match="no-such-claude"):
        call(["no-such-claude"], tmp_path)
