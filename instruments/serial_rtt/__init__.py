"""Serial + RTT + SWO instrument bridge."""

from __future__ import annotations

import logging
from typing import Callable

log = logging.getLogger(__name__)


class SerialRTT:
 """Serial/RTT/SWO monitor bridge."""

 def __init__(self, sim_mode: bool = True):
  self.sim_mode = sim_mode
  self.open_flag = False
  self._lines: list[str] = []

 def open(self, port: str, baud: int) -> dict[str, Any]:
  self.open_flag = True
  log.info("SerialRTT: Would open %s @ %d", port, baud)
  return {"status": "opened", "port": port, "baud": baud}

 def close(self) -> dict[str, Any]:
  self.open_flag = False
  return {"status": "closed"}

 def read_lines(self, n: int = 5) -> list[str]:
  if not self.open_flag:
   raise RuntimeError("SerialRTT not open")
  return self._lines[:n]

 def write(self, data: str) -> dict[str, Any]:
  log.info("SerialRTT: Would write %s", data)
  return {"status": "written", "bytes": len(data)}

 def monitor(self, callback: Callable[[str], None], duration_s: float = 2.0) -> list[str]:
  """Stream telemetry lines to callback."""
  fake = [
   "[SYS] Boot OK",
   "[IMU] MPU6000 ready",
   "[MOT] Disarmed",
   "[RC] ELRS link 150Hz",
   "[PWR] 3V3=3.31V 5V=5.02V VBAT=12.4V",
  ]
  captured = []
  for line in fake:
   callback(line)
   captured.append(line)
  return captured
