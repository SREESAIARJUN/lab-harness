"""Safety engine tests."""

from __future__ import annotations

import pytest
from pathlib import Path

from core.safety_engine import load_safety, gate_motor_inhibit, gate_rail_sequence, SafetyError

FIXTURE = Path(__file__).resolve().parent.parent / "profiles" / "ai-voice-drone" / "safety.yaml"


def test_load_safety_returns_dict():
    safety = load_safety(FIXTURE)
    assert isinstance(safety, dict)
    assert "motor_inhibit" in safety


def test_gate_motor_inhibit_passes():
    safety = load_safety(FIXTURE)
    # Should not raise
    gate_motor_inhibit(safety, True, True, "ARM_MOTORS_CONFIRMED")


def test_gate_motor_inhibit_denies_missing_hardware():
    safety = load_safety(FIXTURE)
    with pytest.raises(SafetyError):
        gate_motor_inhibit(safety, False, True, "ARM_MOTORS_CONFIRMED")


def test_gate_motor_inhibit_denies_wrong_phrase():
    safety = load_safety(FIXTURE)
    with pytest.raises(SafetyError):
        gate_motor_inhibit(safety, True, True, "WRONG_PHRASE")


def test_gate_rail_sequence_passes():
    safety = load_safety(FIXTURE)
    # Should not raise
    gate_rail_sequence(safety, {"3v3": 3.3, "5v": 5.0, "vbat": 12.0})


def test_gate_rail_sequence_denies_out_of_range():
    safety = load_safety(FIXTURE)
    with pytest.raises(SafetyError):
        gate_rail_sequence(safety, {"5v": 6.0})
