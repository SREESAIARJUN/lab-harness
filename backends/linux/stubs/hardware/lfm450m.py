"""Stub: LFM-450M RF module (450 MHz telemetry / control)."""
from __future__ import annotations

import random
import time


class LFM450MStub:
 """Simulated LFM-450M 450 MHz RF link."""

 def __init__(self, port="/dev/ttyACM0", baud=115200):
  self.port = port
  self.baud = baud
  self.connected = False
  self.freq_mhz = 450.0
  self.tx_power_dbm = 17
  self.modulation = "FSK"

 def connect(self) -> bool:
  self.connected = True
  return True

 def disconnect(self) -> None:
  self.connected = False

 def send_frame(self, frame_id: int, payload: bytes) -> int:
  if not self.connected:
   raise IOError("LFM-450M not connected")
  return len(payload)

 def recv_frame(self, timeout_s: float = 1.0) -> dict | None:
  if not self.connected:
   return None
  time.sleep(0.01)
  if random.random() < 0.25:
   return {
    "frame_id": random.randint(1, 255),
    "rssi_dbm": random.randint(-90, -40),
    "snr_db": round(random.uniform(3.0, 15.0), 1),
    "payload_len": random.randint(8, 64),
    "timestamp_us": int(time.time() * 1e6),
   }
  return None

 def set_freq(self, mhz: float) -> None:
  self.freq_mhz = mhz

 def set_power(self, dbm: int) -> None:
  self.tx_power_dbm = max(2, min(27, dbm))

 def get_stats(self) -> dict:
  return {
   "port": self.port,
   "baud": self.baud,
   "connected": self.connected,
   "freq_mhz": self.freq_mhz,
   "tx_power_dbm": self.tx_power_dbm,
   "modulation": self.modulation,
   "tx_count": random.randint(100, 10000),
   "rx_count": random.randint(100, 10000),
   "tx_err": random.randint(0, 5),
   "rx_err": random.randint(0, 3),
  }
