# Voice Latency Skill

Measure end-to-end voice command latency on the drone stack.

## Procedure
1. Send a known-voice command (e.g. "land") to the runtime WebSocket (`ws://<pi-ip>:8765/v1/command`).
2. Record wall-clock time at send.
3. Parse FDR log or WebSocket reply for `ModeGrant` / `LAND` transfer timestamp.
4. Compute `latency_ms = t_land_transfer - t_command_sent`.

## Assertions
- `latency_ms <= 180`
- MAVLink command accepted (`COMMAND_ACK` with `MAV_CMD_NAV_LAND`).

## Output
Write JSONL evidence entry:
 {target, skill, latency_ms, passed, mavlink_ack, timestamp}

## Safety
No flight mode change without explicit operator authentication.
