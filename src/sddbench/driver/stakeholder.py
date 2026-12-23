"""Who answers the agent at a gate: a fixed policy, or the stakeholder service over HTTP."""

from __future__ import annotations

import urllib.error
import urllib.request
from typing import Literal, Protocol

from pydantic import BaseModel, Field, ValidationError

from sddbench.driver.errors import DriverError


class StakeholderError(DriverError):
    """The stakeholder could not be reached or gave an unreadable reply."""


class GateRequest(BaseModel):
    step: str
    kind: Literal["question", "approval"]
    message: str
    artifacts: dict[str, str] = Field(default_factory=dict)


class GateReply(BaseModel):
    verdict: Literal["answer", "approve", "reject"]
    text: str = ""
    facts: list[str] = Field(default_factory=list)
    reason: str = ""


class Stakeholder(Protocol):
    def respond(self, request: GateRequest) -> GateReply: ...


class FixedReplyStakeholder:
    """Answers every question with the same text and approves everything (the rubber-stamp control)."""

    def __init__(self, reply: str) -> None:
        self.reply = reply

    def respond(self, request: GateRequest) -> GateReply:
        if request.kind == "approval":
            return GateReply(verdict="approve")
        return GateReply(verdict="answer", text=self.reply)


class HttpStakeholder:
    """Posts each gate request as JSON to the stakeholder service and reads its JSON reply."""

    def __init__(self, url: str, timeout: float = 120.0) -> None:
        self.url = url
        self.timeout = timeout

    def respond(self, request: GateRequest) -> GateReply:
        http_request = urllib.request.Request(
            self.url,
            data=request.model_dump_json().encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(http_request, timeout=self.timeout) as response:
                body = response.read()
            return GateReply.model_validate_json(body)
        except (urllib.error.URLError, OSError) as exc:
            raise StakeholderError(f"stakeholder service at {self.url} failed: {exc}") from exc
        except ValidationError as exc:
            raise StakeholderError(f"stakeholder service at {self.url} gave an unreadable reply") from exc
