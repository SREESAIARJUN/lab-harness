"""Stub: Brushless ESC (PWM + telemetry)."""
from __future__ import annotations

import random


class ESCStub:
 """Simulated 4-in-1 ESC."""

 def __init__(self, pwm_pin: int = 18, count: int = 4):
  self.pwm_pin = pwm_pin
  self.count = count
  self.armed = False
  self.throttle = [0.0] * count
  self.rpm = [0] * count

 def arm(self) -> bool:
  self.armed = True
  return True

 def disarm(self) -> None:
  self.armed = False
  self.throttle = [0.0] * self.count
  self.rpm = [0] * self.count

 def set_throttle(self, motor: int, value: float) -> None:
  if not self.armed:
   raise IOError("ESC not armed")
  self.throttle[motor] = max(0.0, min(1.0, value))
  self.rpm[motor] = int(self.throttle[motor] * 25000)

 def get_telemetry(self) -> dict:
  return {
   "armed": self.armed,
   "throttle": list(self.throttle),
   "rpm": list(self.rpm),
   "voltage_v": round(random.uniform(14.8, 16.8), 2),
   "current_a": round(random.uniform(0.5, 30.0), 1),
   "temp_c": random.randint(30, 90),
   "consumed_mah": random.randint(100, 5000),
  }
