"""Lab Harness Safety Engine."""

from __future__ import annotations

from pathlib import Path

try:
    import yaml
except ImportError:
    yaml = None

from .evidence import EvidenceRecord

SAFETY_YAML = Path(__file__).resolve().parent.parent / "profiles" / "ai-voice-drone" / "safety.yaml"


class SafetyError(Exception):
    """Raised when a safety gate is not passed."""


def load_safety(path: Path | None = None) -> dict:
    """Load safety.yaml as a dict."""
    path = path or SAFETY_YAML
    if not path.exists():
        return {}
    text = path.read_text(encoding="utf-8")
    if yaml is None:
        return {}
    return yaml.safe_load(text) or {}


def gate_motor_inhibit(
    safety: dict,
    hardware_inhibited: bool,
    software_flag: bool,
    human_phrase: str,
) -> None:
    """Raise SafetyError unless all motor-inhibit gates pass."""
    policy = safety.get("motor_inhibit", {})
    required_phrase = policy.get("human_phrase", "")
    if not hardware_inhibited:
        raise SafetyError("Motor inhibit: hardware pin not HIGH.")
    if not software_flag:
        raise SafetyError("Motor inhibit: software flag not set.")
    if human_phrase != required_phrase:
        raise SafetyError(
            f"Motor inhibit: wrong or missing human phrase (need {required_phrase!r})."
        )


def gate_rail_sequence(safety: dict, rail_readings: dict[str, float]) -> None:
    """Raise SafetyError if any rail is outside its voltage window."""
    sequence = safety.get("rail_sequence", [])
    limits = {r["name"]: r for r in sequence}
    for rail_name, measured_v in rail_readings.items():
        if rail_name not in limits:
            continue
        rail = limits[rail_name]
        min_v = rail.get("min_v", 0)
        max_v = rail.get("max_v", 999)
        if not (min_v <= measured_v <= max_v):
            raise SafetyError(
                f"Rail {rail_name}: {measured_v}V outside [{min_v}, {max_v}]V."
            )
