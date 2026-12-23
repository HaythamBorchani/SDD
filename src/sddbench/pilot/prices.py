"""The protocol's fixed price sheet, so cost never depends on what the tool reports."""

from __future__ import annotations

from typing import NamedTuple

from sddbench.driver.backend import Usage
from sddbench.pilot.errors import PilotError


class Price(NamedTuple):
    """US$ per million tokens."""

    input: float
    output: float
    cache_read: float
    cache_write: float


# Anthropic's published prices as of 2026-11-03; cache writes assumed at 1.25 x input.
PRICES = {
    "claude-opus-5-5": Price(4.00, 20.00, 0.20, 5.00),
    "claude-sonnet-5-5": Price(2.00, 10.00, 0.10, 2.50),
}

# Planning estimate per baseline episode; method arms add about 40%.
ESTIMATE = Usage(input=300_000, cache_write=0, cache_read=2_700_000, output=150_000)
METHOD_FACTOR = 1.4


def price_for(model: str) -> Price:
    if model not in PRICES:
        raise PilotError(f"no price for model '{model}'; known: {', '.join(PRICES)}")
    return PRICES[model]


def cost_usd(usage: Usage, model: str) -> float:
    p = price_for(model)
    return (
        usage.input * p.input
        + usage.output * p.output
        + usage.cache_read * p.cache_read
        + usage.cache_write * p.cache_write
    ) / 1_000_000


def estimate_usd(model: str, *, baseline: bool) -> float:
    return cost_usd(ESTIMATE, model) * (1.0 if baseline else METHOD_FACTOR)
