import json
import threading
from collections.abc import Iterator
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest

from sddbench.driver.stakeholder import (
    FixedReplyStakeholder,
    GateRequest,
    HttpStakeholder,
    StakeholderError,
)


def test_fixed_reply_answers_questions_with_its_text() -> None:
    reply = FixedReplyStakeholder("Go ahead.").respond(
        GateRequest(step="Specify", kind="question", message="A?")
    )
    assert reply.verdict == "answer"
    assert reply.text == "Go ahead."


def test_fixed_reply_approves_every_approval_request() -> None:
    request = GateRequest(step="Plan", kind="approval", message="Done.", artifacts={"plan.md": "x"})
    assert FixedReplyStakeholder("Go ahead.").respond(request).verdict == "approve"


class Service:
    def __init__(self) -> None:
        self.received: list[dict[str, object]] = []
        self.status = 200
        self.body = json.dumps({"verdict": "answer", "text": "Due dates are optional.", "facts": ["F3"]})


@pytest.fixture
def service() -> Iterator[tuple[Service, str]]:
    state = Service()

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self) -> None:
            length = int(self.headers["Content-Length"])
            state.received.append(json.loads(self.rfile.read(length)))
            self.send_response(state.status)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(state.body.encode())

        def log_message(self, *args: object) -> None:
            pass

    server = HTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield state, f"http://127.0.0.1:{server.server_port}/gate"
    server.shutdown()
    server.server_close()


def test_http_stakeholder_posts_the_request_and_returns_the_reply(service: tuple[Service, str]) -> None:
    state, url = service
    reply = HttpStakeholder(url).respond(GateRequest(step="Specify", kind="question", message="Optional?"))
    assert reply.text == "Due dates are optional."
    assert reply.facts == ["F3"]
    assert state.received == [
        {"step": "Specify", "kind": "question", "message": "Optional?", "artifacts": {}}
    ]


def test_server_error_raises_a_stakeholder_error_naming_the_url(service: tuple[Service, str]) -> None:
    state, url = service
    state.status = 500
    with pytest.raises(StakeholderError, match=url):
        HttpStakeholder(url).respond(GateRequest(step="S", kind="question", message="?"))


def test_unreadable_reply_raises_a_stakeholder_error(service: tuple[Service, str]) -> None:
    state, url = service
    state.body = "not json"
    with pytest.raises(StakeholderError, match=url):
        HttpStakeholder(url).respond(GateRequest(step="S", kind="question", message="?"))


def test_unreachable_service_raises_a_stakeholder_error() -> None:
    url = "http://127.0.0.1:9/gate"
    with pytest.raises(StakeholderError, match="127.0.0.1:9"):
        HttpStakeholder(url, timeout=2).respond(GateRequest(step="S", kind="question", message="?"))
