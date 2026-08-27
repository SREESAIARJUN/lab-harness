"""Stub: GPS module (UBLOX / M10)."""
from __future__ import annotations

import random
import time


class GPSStub:
 """Simulated GPS receiver."""

 def __init__(self, port="/dev/ttyACM1", baud=38400):
  self.port = port
  self.baud = baud
  self.connected = False
  self.lat = 12.9716
  self.lon = 77.5946
  self.alt_m = 920.0
  self.fix = False
  self.satellites = 0

 def connect(self) -> bool:
  self.connected = True
  return True

 def disconnect(self) -> None:
  self.connected = False

 def read_nmea(self, timeout_s: float = 1.0) -> str | None:
  if not self.connected:
   return None
  time.sleep(0.05)
  if random.random() < 0.4:
   self.satellites = random.randint(6, 14)
   self.fix = self.satellites >= 6
   return "$GPGGA,{}000,{:09.4f},{:010.4f},1,{:02d},1.5,{},M,,M,*{}".format(
    int(time.time()) % 86400,
    self.lat + random.uniform(-0.0001, 0.0001),
    self.lon + random.uniform(-0.0001, 0.0001),
    self.satellites,
    self.alt_m + random.uniform(-0.5, 0.5),
    random.randint(0, 255),
   )
  return None

 def get_fix(self) -> dict:
  return {
   "fix": self.fix,
   "satellites": self.satellites,
   "lat": self.lat,
   "lon": self.lon,
   "alt_m": self.alt_m,
  }
