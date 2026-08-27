# Lab Harness — AI Voice-Control Drone

[![Status](https://img.shields.io/badge/status-active-success)]()
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

> Thin orchestrator layer over open-source embedded tooling.
> Drives **STM32 flight controller + Pi 5 → RK3588** through a closed loop:
> generate → build → flash → observe → measure → assert → evidence.

## Why this exists

Commercial tools (Enlab, Embedder) are either unproven + priced
or closed-source + generic. This harness uses open pieces (Firment, AEL,
BugBuster, KiCad MCP, probe-rs) with a thin drone-specific layer that owns
the safety rules, domain tests, and evidence.

## What's inside

```
lab-harness/
├── core/ Hermes config, safety engine, evidence
├── backends/
│ ├── mcu/ STM32 (probe-rs / Firment / OpenOCD)
│ ├── linux/ Pi 5 / RK3588 (SSH + gpiod + systemd)
│ └── eda/ KiCad (schematic + PCB)
├── instruments/
│ ├── bugbuster/ MCP bridge to BugBuster hardware
│ └── serial_rtt/ Serial + RTT monitor
├── knowledge/ SVDs, cheatsheets, datasheets, board YAMLs
├── profiles/ai-voice-drone/ # Safety, domain skills, evidence templates
├── sim/ Sensor/actuator mocks for safe iteration
├── scripts/lab Single entry point
├── ci/ Overnight HIL runner
└── tests/ Safety + evidence + skill tests
```

## Quick start

```bash
# Install Python deps
python -m pip install -r requirements.txt

# Run a closed-loop skill
python scripts/lab "On STM32 FC + Pi 5, flash blinky and verify UART hello"
```

## Safety (non-negotiable)

- Motors stay inhibited in the lab unless a human confirms + hardware interlock is active.
- All rail enable is ordered + current-checked.
- No standalone arm/disarm/kill tool exists in this harness.

## Docs

- [ARCHITECTURE.md](ARCHITECTURE.md) — detailed system design.
- [SAFETY.md](SAFETY.md) — safety rules and enforcement.
- [docs/CURRENT_CAPABILITIES.md](../../docs/CURRENT_CAPABILITIES.md) — what works now.
