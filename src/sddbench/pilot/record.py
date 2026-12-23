"""The JSON record every pilot run leaves behind."""

from __future__ import annotations

from pathlib import Path

from pydantic import BaseModel, Field

from sddbench.driver.loop import Call, Exchange


class RunRecord(BaseModel):
    run_id: str
    arm: str
    arm_version: str
    task: str
    rep: int
    outcome: str
    message: str
    started_at: str
    wall_seconds: float
    model: str
    agent_version: str
    runner_commit: str
    gate_reply: str
    calls: list[Call]
    tokens: dict[str, int]
    cost_usd: float
    turns: int
    interventions: int
    corrective_interventions: int = 0
    stakeholder_turns: int = 0
    exchanges: list[Exchange] = Field(default_factory=list)
    tests_passed: int
    tests_total: int
    partial_credit: float
    resolved: bool
    contaminated: bool
    workspace: str
    transcripts_dir: str


def records_dir(results_dir: Path) -> Path:
    return results_dir / "pilot"


def write_record(record: RunRecord, results_dir: Path) -> Path:
    folder = records_dir(results_dir)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{record.run_id}.json"
    path.write_text(record.model_dump_json(indent=2), encoding="utf-8")
    return path


def read_records(results_dir: Path) -> list[RunRecord]:
    folder = records_dir(results_dir)
    return [
        RunRecord.model_validate_json(p.read_text(encoding="utf-8")) for p in sorted(folder.glob("*.json"))
    ]
