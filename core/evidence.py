"""Lab Harness - Evidence Engine."""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from uuid import uuid4

EVIDENCE_ROOT = Path(os.environ.get("LAB_EVIDENCE_DIR", "evidence"))

REPRODUCE_TEMPLATE = (
    "#!/usr/bin/env bash\n"
    "# Reproduce run {run_id}\n"
    "# Generated {timestamp}\n"
    "# Firmware SHA-256: {fw_sha}\n"
    "# Board config hash: {board_hash}\n"
    'python scripts/lab \"{goal}\"\n'
)


@dataclass
class EvidenceRecord:
    """Structured record for one HIL run."""

    run_id: str = field(default_factory=lambda: str(uuid4()))
    timestamp: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )
    target: str = ""
    skill: str = ""
    goal: str = ""
    command: str = ""
    tool_results: list[dict[str, Any]] = field(default_factory=list)
    passed: bool = False
    failure_reason: str = ""
    fw_sha256: str = ""
    board_hash: str = ""
    firmware_path: str = ""
    meta: dict[str, Any] = field(default_factory=dict)

    def to_jsonl(self) -> str:
        return json.dumps(asdict(self), ensure_ascii=False) + "\n"

    def to_summary(self) -> dict[str, Any]:
        d = asdict(self)
        d["evidence_path"] = str(self.evidence_path())
        d["reproduce_path"] = str(self.reproduce_path())
        return d

    def evidence_path(self) -> Path:
        day = self.timestamp[:10]
        return EVIDENCE_ROOT / day / f"{self.run_id}.jsonl"

    def summary_path(self) -> Path:
        day = self.timestamp[:10]
        return EVIDENCE_ROOT / day / f"{self.run_id}.summary.json"

    def reproduce_path(self) -> Path:
        day = self.timestamp[:10]
        return EVIDENCE_ROOT / day / f"{self.run_id}.reproduce.sh"

    def write(self) -> Path:
        day_dir = EVIDENCE_ROOT / self.timestamp[:10]
        day_dir.mkdir(parents=True, exist_ok=True)
        self.evidence_path().write_text(self.to_jsonl(), encoding="utf-8")
        self.summary_path().write_text(
            json.dumps(self.to_summary(), indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        self.reproduce_path().write_text(
            REPRODUCE_TEMPLATE.format(
                run_id=self.run_id,
                timestamp=self.timestamp,
                fw_sha=self.fw_sha256 or "N/A",
                board_hash=self.board_hash or "N/A",
                goal=self.goal,
            ),
            encoding="utf-8",
        )
        self.reproduce_path().chmod(0o755)
        return self.evidence_path()


def compute_file_sha256(path: str | Path) -> str:
    """Return SHA-256 hex digest of a file, or empty string on error."""
    try:
        h = hashlib.sha256()
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(), b""):
                h.update(chunk)
            return h.hexdigest()
    except OSError:
        return ""


def compute_board_hash(board_yaml_path: str | Path) -> str:
    """Return SHA-256 of the board YAML content."""
    try:
        return hashlib.sha256(Path(board_yaml_path).read_bytes()).hexdigest()
    except OSError:
        return ""


def git_commit_evidence(evidence_dir: Path | None = None) -> bool:
    """Git-commit the evidence directory if it is inside a git work tree."""
    target = evidence_dir or EVIDENCE_ROOT
    try:
        result = subprocess.run(
            ["git", "-C", str(target), "rev-parse", "--show-toplevel"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        if result.returncode != 0:
            return False
        repo_root = result.stdout.strip()
        try:
            target.resolve().relative_to(Path(repo_root).resolve())
        except ValueError:
            return False
        subprocess.run(["git", "-C", repo_root, "add", str(target)], check=False)
        subprocess.run(
            [
                "git",
                "-C",
                repo_root,
                "commit",
                "-m",
                f"evidence: HIL run {datetime.now(timezone.utc).isoformat()[:19]}",
            ],
            check=False,
        )
        return True
    except (OSError, subprocess.TimeoutExpired):
        return False
