"""Simulated UART/serial backend for lab-harness."""

from __future__ import annotations

import time
from typing import Callable


class SimSerial:
 """Simulated UART/serial port with drone telemetry buffer."""

 TELEMETRY_LINES = [
  "[SYS] Boot OK",
  "[IMU] MPU6000 ready",
  "[IMU] ICM42688 accel 16G gyro 2000DPS",
  "[BARO] BMP280 pressure 1013.25 hPa temp 25.1C",
  "[MAG] IST8310 compass calibrated",
  "[TOF] VL53L5CX 8x8 ranging ready",
  "[MOT] Disarmed",
  "[MOT] PWM 1000us all motors",
  "[RC] ELRS link 150Hz RSSI -65dBm",
  "[PWR] 3V3=3.31V 5V=5.02V VBAT=12.4V",
  "[PWR] 3V3=3.30V 5V=5.01V VBAT=12.3V",
  "[NAV] GPS 3D fix 12 sat HDOP 0.8",
  "[NAV] VIO active pos(0.1, 0.2, -1.5) vel(0,0,0)",
  "[AUDIO] Voice pipeline idle latency 45ms",
 ]

 def __init__(self, port: str = "/dev/ttyACM0", baud: int = 115200):
  self.port = port
  self.baud = baud
  self.open_flag = False
  self._buffer = list(self.TELEMETRY_LINES)
  self._write_log: list[str] = []

 def open(self) -> dict:
  self.open_flag = True
  return {"status": "opened", "port": self.port, "baud": self.baud}

 def close(self) -> dict:
  self.open_flag = False
  return {"status": "closed", "port": self.port}

 def read_lines(self, n: int = 5) -> list[str]:
  if not self.open_flag:
   raise RuntimeError("Serial port not open")
  lines = self._buffer[:n]
  self._buffer = self._buffer[n:] + self._buffer[:n] # rotate
  return lines

 def write(self, data: str) -> dict:
  self._write_log.append(data)
  return {"status": "written", "bytes": len(data.encode())}

 def read_until(self, delimiter: str, timeout_s: float = 5.0) -> str:
  if not self.open_flag:
   raise RuntimeError("Serial port not open")
  for line in self._buffer:
   if delimiter in line:
    return line
  return self._buffer[0] if self._buffer else ""

 def monitor(self, callback: Callable[[str], None], duration_s: float = 2.0) -> list[str]:
  """Emit telemetry lines to callback for duration_s."""
  captured = []
  idx = 0
  while idx < 8: # simulate ~8 lines over duration
   line = self._buffer[idx % len(self._buffer)]
   callback(line)
   captured.append(line)
   idx += 1
  return captured

 def __repr__(self) -> str:
  return f"SimSerial(port={self.port}, baud={self.baud}, open={self.open_flag})"
