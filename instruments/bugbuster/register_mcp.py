"""BugBuster MCP server registration for Hermes."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

BB_MCP_DIR = (
 Path(__file__).resolve().parent.parent.parent
 / "vendor"
 / "BugBuster"
 / "python"
 / "bugbuster_mcp"
)


def register() -> None:
 if not BB_MCP_DIR.exists():
 print(f"BugBuster MCP not found at {BB_MCP_DIR}", file=sys.stderr)
 sys.exit(1)
 print(f"BugBuster MCP dir: {BB_MCP_DIR}")
 print("Register with Hermes using:")
 print(f" hermes mcp add bugbuster -- python {BB_MCP_DIR / 'server.py'}")
 print("Or run directly:")
 print(f" python -m bugbuster_mcp.server")


if __name__ == "__main__":
 register()
