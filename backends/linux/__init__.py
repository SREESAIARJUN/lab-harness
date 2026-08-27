"""Linux backend — SSH / systemd / gpiod wrapper for Pi 5 / RK3588."""
from __future__ import annotations

import logging
import os
import subprocess
from typing import Any

log = logging.getLogger(__name__)


class LinuxBackend:
 """SSH-backed Linux backend with Docker fallback."""

 def __init__(self, host="pi5.local", user="pi", ssh_key="~/.ssh/id_ed25519",
                docker_container=None):
  self.host = host
  self.user = user
  self.ssh_key = ssh_key
  self.docker_container = docker_container
  self.connected = False
  self._use_docker = bool(docker_container)

 def _docker_exec(self, cmd: str, timeout: int = 30) -> dict[str, Any]:
  if not self.docker_container:
   return {"status": "error", "message": "no docker container configured"}
  try:
   full = ["docker", "exec", self.docker_container, "bash", "-c", cmd]
   proc = subprocess.run(full, capture_output=True, text=True, timeout=timeout)
   return {
    "status": "ok" if proc.returncode == 0 else "error",
    "command": cmd,
    "exit_code": proc.returncode,
    "stdout": proc.stdout,
    "stderr": proc.stderr,
    "mode": "docker",
   }
  except Exception as exc:
   return {"status": "error", "command": cmd, "message": str(exc), "mode": "docker"}

 def _ssh_base(self) -> list[str]:
  key = os.path.expanduser(self.ssh_key)
  return ["ssh", "-i", key, "-o", "StrictHostKeyChecking=no",
   "-o", "ConnectTimeout=5", f"{self.user}@{self.host}"]

 def _ssh_exec(self, cmd: str, timeout: int = 30) -> dict[str, Any]:
  if self._use_docker:
   return self._docker_exec(cmd, timeout=timeout)
  try:
   full = self._ssh_base() + [cmd]
   proc = subprocess.run(full, capture_output=True, text=True, timeout=timeout)
  except Exception:
   self._use_docker = True
   return self._docker_exec(cmd, timeout=timeout)
  if proc.returncode != 0:
   return {"status": "error", "command": cmd, "exit_code": proc.returncode,
    "stdout": proc.stdout, "stderr": proc.stderr, "mode": "ssh"}
  return {"status": "ok", "command": cmd, "exit_code": 0,
   "stdout": proc.stdout, "stderr": proc.stderr, "mode": "ssh"}

 def ssh_run(self, cmd: str) -> dict[str, Any]:
  return self._ssh_exec(cmd)

 def scp_put(self, local: str, remote: str) -> dict[str, Any]:
  if self._use_docker:
   return self._docker_exec(f"cp {local} {remote}")
  cmd = f"scp {local} {self.user}@{self.host}:{remote}"
  return self._ssh_exec(cmd)

 def scp_get(self, remote: str, local: str) -> dict[str, Any]:
  if self._use_docker:
   return self._docker_exec(f"cp {remote} {local}")
  cmd = f"scp {self.user}@{self.host}:{remote} {local}"
  return self._ssh_exec(cmd)

 def systemd_restart(self, unit: str) -> dict[str, Any]:
  result = self._ssh_exec(f"sudo systemctl restart {unit}")
  result["unit"] = unit
  result["action"] = "restarted"
  return result

 def systemd_status(self, unit: str) -> dict[str, Any]:
  result = self._ssh_exec(f"sudo systemctl is-active {unit}")
  stdout = result.get("stdout", "").strip()
  return {
   "active": stdout,
   "sub": stdout,
   "unit": unit,
   "description": f"{unit} service",
  }

 def journal_tail(self, unit: str, lines: int = 50) -> list[str]:
  result = self._ssh_exec(f"sudo journalctl -u {unit} -n {lines}")
  stdout = result.get("stdout", "")
  return stdout.splitlines() if stdout else []

 def gpio_export(self, pin: str) -> dict[str, Any]:
  return self._ssh_exec(f"echo {pin} | sudo tee /sys/class/gpio/export")

 def gpio_write(self, pin: str, value: int) -> dict[str, Any]:
  return self._ssh_exec(f"echo {value} | sudo tee /sys/class/gpio/gpio{pin}/value")

 def gpio_read(self, pin: str) -> dict[str, Any]:
  result = self._ssh_exec(f"cat /sys/class/gpio/gpio{pin}/value")
  value = result.get("stdout", "0").strip()
  return {"pin": pin, "value": int(value) if value.isdigit() else 0}

 def dtoverlay_apply(self, name: str, params: dict | None = None) -> dict[str, Any]:
  param_str = ""
  if params:
   param_str = " " + " ".join(f"{k}={v}" for k, v in params.items())
  return self._ssh_exec(f"sudo dtoverlay {name}{param_str}")

 def health_check(self) -> dict[str, Any]:
  if self._use_docker:
   return self._docker_exec("echo OK")
  return self._ssh_exec("echo OK")
