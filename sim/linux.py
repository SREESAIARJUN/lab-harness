"""Simulated Linux host (Pi 5 / RK3588) backend."""

from __future__ import annotations

from typing import Any


class SimLinuxHost:
 """Simulated Linux SBC via SSH."""

 def __init__(self, hostname: str = "pi5.local", user: str = "pi", ssh_key: str = "~/.ssh/id_ed25519"):
  self.hostname = hostname
  self.user = user
  self.ssh_key = ssh_key
  self.connected = False
  self._gpio: dict[str, int] = {}

 def ssh_connect(self) -> dict:
  self.connected = True
  return {"status": "connected", "host": self.hostname, "user": self.user}

 def ssh_run(self, cmd: str) -> dict[str, Any]:
  return {"status": "ok", "command": cmd, "stdout": "simulated output", "exit_code": 0}

 def ssh_journal(self, unit: str, lines: int = 50) -> list[str]:
  fake = [
   "[{unit}] Started voice pipeline service",
   "[{unit}] Whisper model loaded latency 42ms",
   "[{unit}] TTS engine ready latency 28ms",
   "[{unit}] MAVLink router active on /dev/ttyS0",
   "[{unit}] Heartbeat sent to FC",
  ]
  return [l.format(unit=unit) for l in fake * 10]

 def scp_put(self, local: str, remote: str) -> dict:
  return {"status": "ok", "direction": "put", "local": local, "remote": remote, "bytes": 10240}

 def scp_get(self, remote: str, local: str) -> dict:
  return {"status": "ok", "direction": "get", "remote": remote, "local": local, "bytes": 4096}

 def gpio_export(self, pin: str) -> dict:
  return {"status": "ok", "pin": pin}

 def gpio_set(self, pin: str, value: int) -> dict:
  self._gpio[pin] = value
  return {"status": "ok", "pin": pin, "value": value}

 def gpio_read(self, pin: str) -> dict[str, Any]:
  return {"pin": pin, "value": self._gpio.get(pin, 0)}

 def dtoverlay_apply(self, name: str, params: dict | None = None) -> dict:
  return {"status": "ok", "overlay": name, "params": params or {}}

 def systemd_restart(self, unit: str) -> dict:
  return {"status": "ok", "unit": unit, "action": "restarted"}

 def systemd_status(self, unit: str) -> dict[str, Any]:
  return {"active": "active", "sub": "running", "unit": unit}

 def __repr__(self) -> str:
  return f"SimLinuxHost(host={self.hostname}, user={self.user})"
