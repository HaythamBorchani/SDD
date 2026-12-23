"""Per-arm summary of pilot run records."""

from __future__ import annotations

import statistics
from collections import defaultdict

from sddbench.pilot.record import RunRecord

HEADER = [
    "Arm",
    "Task",
    "Scored runs",
    "Infra failures",
    "Partial credit",
    "Resolved",
    "Cost (US$)",
    "Wall time (min)",
    "Turns",
    "Interventions",
    "Contaminated",
]


def _mean_sd(values: list[float], digits: int = 2) -> str:
    if not values:
        return "—"
    sd = statistics.stdev(values) if len(values) > 1 else 0.0
    return f"{statistics.fmean(values):.{digits}f} ± {sd:.{digits}f}"


def summarize(records: list[RunRecord]) -> list[list[str]]:
    groups: dict[tuple[str, str], list[RunRecord]] = defaultdict(list)
    for r in records:
        groups[(r.arm, r.task)].append(r)
    rows = []
    for (arm, task), runs in sorted(groups.items()):
        scored = [r for r in runs if r.outcome != "infra_failure"]
        rows.append(
            [
                arm,
                task,
                str(len(scored)),
                str(len(runs) - len(scored)),
                _mean_sd([r.partial_credit for r in scored]),
                f"{sum(r.resolved for r in scored)}/{len(scored)}",
                _mean_sd([r.cost_usd for r in scored]),
                _mean_sd([r.wall_seconds / 60 for r in scored], 1),
                _mean_sd([float(r.turns) for r in scored], 1),
                _mean_sd([float(r.interventions) for r in scored], 1),
                str(sum(r.contaminated for r in scored)),
            ]
        )
    return rows


def render_markdown(records: list[RunRecord]) -> str:
    rows = summarize(records)
    lines = [
        "# Pilot results",
        "",
        "Smoke test on the owner's machine: one fixed gate reply, no stakeholder. Not evidence.",
        "",
        "Mean ± standard deviation over scored runs. Infrastructure failures are counted, not scored.",
        "",
        "| " + " | ".join(HEADER) + " |",
        "|" + "---|" * len(HEADER),
    ]
    lines += ["| " + " | ".join(row) + " |" for row in rows]
    return "\n".join(lines) + "\n"
