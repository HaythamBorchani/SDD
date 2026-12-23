from pathlib import Path

import pytest
import yaml
from conftest import METHODS, write

from sddbench.pilot.errors import PilotError
from sddbench.pilot.models import load_arm, render

PILOT_ARMS = ["spec-kit", "openspec", "no-spec"]


@pytest.mark.parametrize("arm_id", PILOT_ARMS)
def test_pilot_arm_has_headless_steps_starting_in_a_new_session(arm_id: str) -> None:
    arm = load_arm(METHODS, arm_id)
    assert arm.id == arm_id
    assert arm.steps
    assert arm.steps[0].session == "new"
    assert any("{brief}" in step.prompt for step in arm.steps)
    assert any("{facts}" in step.prompt for step in arm.steps)


@pytest.mark.parametrize("arm_id", PILOT_ARMS)
def test_pilot_arm_description_still_installs(inst, arm_id: str) -> None:
    meta = yaml.safe_load((METHODS / arm_id / "meta.yaml").read_text(encoding="utf-8"))
    assert inst.validate(meta, METHODS / arm_id) == []


def test_spec_kit_converge_loop_is_capped_at_three() -> None:
    converge = load_arm(METHODS, "spec-kit").steps[-1]
    assert converge.repeat_until == "Converged"
    assert converge.max_repeats == 3


def test_render_fills_brief_and_facts_and_keeps_other_braces() -> None:
    assert render("Do {brief}. Facts: {facts}. Keep {this}.", "X", "Y") == "Do X. Facts: Y. Keep {this}."


def test_arm_without_headless_steps_is_not_runnable() -> None:
    with pytest.raises(PilotError, match="kiro"):
        load_arm(METHODS, "kiro")


def test_unknown_arm_is_rejected() -> None:
    with pytest.raises(PilotError, match="nope"):
        load_arm(METHODS, "nope")


def test_first_step_continuing_a_session_is_rejected(tmp_path: Path) -> None:
    write(
        tmp_path / "bad" / "meta.yaml",
        """
        id: bad
        upstream: {version: "1"}
        headless:
          steps:
            - {name: One, prompt: "{brief}", session: continue}
        """,
    )
    with pytest.raises(PilotError, match="first step"):
        load_arm(tmp_path, "bad")
