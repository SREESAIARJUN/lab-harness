# Lab Harness — Architecture

## Design Decision

Standalone tools + Hermes as orchestrator + thin custom layer.
Not a heavy reimplementation of Firment/AEL/BugBuster/KiCad.

## Layering

```
Hermes (orchestrator)
 │
 ├── skills/ ← thin Hermes skill definitions
 ├── scripts/lab ← single entry point
 ├── core/ ← safety engine + evidence
 ├── backends/ ← thin wrappers around standalone tools
 │ ├── mcu/ ← probe-rs / Firment CLI
 │ ├── linux/ ← SSH + gpiod + systemd
 │ └── eda/ ← KiCad MCP
 ├── instruments/
 │ ├── bugbuster/ ← MCP bridge
 │ └── serial_rtt/
 ├── knowledge/ ← board YAMLs + SVDs + cheatsheets
 └── profiles/
 └── ai-voice-drone/
 ├── safety.yaml
 ├── SAFETY.md
 └── skills/ ← drone domain skills
```

## Tool routing

- MCU goal → `backends/mcu/` (probe-rs, Firment CLI)
- Linux goal → `backends/linux/` (SSH, gpiod)
- EDA goal → `backends/eda/` (KiCad MCP)
- Drone goal → `profiles/ai-voice-drone/skills/`

## Evidence

Every run writes JSONL + summary + reproduce.sh to `evidence/<date>/<run_id>.*`.
Optional git commit via `core/evidence.git_commit_evidence()`.
