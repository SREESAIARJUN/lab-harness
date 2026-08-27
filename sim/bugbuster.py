"""Simulated BugBuster bench instrument (ADC/DAC/LA/SWD)."""

from __future__ import annotations

import random
from typing import Any


class SimBugBuster:
 """Simulated BugBuster MCP instrument."""

 RAIL_SPECS = {
  "3v3": {"nominal_v": 3.3, "max_ma": 1500, "tolerance_v": 0.05},
  "5v": {"nominal_v": 5.0, "max_ma": 5000, "tolerance_v": 0.1},
  "vbat": {"nominal_v": 12.4, "max_ma": 20000, "tolerance_v": 0.3},
 }

 def __init__(self):
  self.running = False
  self._gpio_state: dict[str, int] = {}

 def start(self) -> dict:
  self.running = True
  return {"status": "started", "firmware": "BugBuster-v1.2.0"}

 def stop(self) -> dict:
  self.running = False
  return {"status": "stopped"}

 def read_rail(self, rail_name: str) -> dict[str, Any]:
  spec = self.RAIL_SPECS.get(rail_name)
  if not spec:
   raise ValueError(f"Unknown rail: {rail_name}")
  v = spec["nominal_v"] + random.uniform(-spec["tolerance_v"], spec["tolerance_v"])
  ma = random.uniform(50, spec["max_ma"] * 0.3)
  return {"rail": rail_name, "voltage_v": round(v, 3), "current_ma": round(ma, 1), "ok": True}

 def capture_trace(self, duration_s: float, channels: list[str]) -> list[dict[str, Any]]:
  samples = int(duration_s * 10)
  trace = []
  for i in range(samples):
   trace.append({
    "timestamp_s": round(i * 0.1, 2),
    "channels": {ch: random.choice([0, 1]) for ch in channels}
   })
  return trace

 def i2c_scan(self, bus: int = 1) -> list[int]:
  return [0x42, 0x76] # VL53L5CX + BMP280

 def gpio_read(self, pin: str) -> dict[str, Any]:
  val = self._gpio_state.get(pin, 0)
  return {"pin": pin, "value": val}

 def gpio_write(self, pin: str, value: int) -> dict[str, Any]:
  self._gpio_state[pin] = 1 if value else 0
  return {"pin": pin, "value": self._gpio_state[pin]}

 def get_tools(self) -> list[str]:
  return ["read_rail", "capture_trace", "i2c_scan", "gpio_read", "gpio_write",
   "set_pwm", "read_adc", "write_dac", "swd_read", "swd_write", "power_cycle"]

 def __repr__(self) -> str:
  return f"SimBugBuster(running={self.running})"
