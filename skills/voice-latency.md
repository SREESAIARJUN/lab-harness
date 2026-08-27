"""Skill: Voice Latency Measurement"""

Measure end-to-end voice command latency on the drone stack.

1. Send command to runtime WebSocket.
2. Record send timestamp.
3. Wait for MAVLink COMMAND_ACK.
4. Compute latency_ms.
5. Assert <= 180ms.
