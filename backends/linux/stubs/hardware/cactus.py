"""Stub: CACTUS radio module (LoRa / telemetry)."""
from __future__ import annotations

import random
import time


class CactusStub:
 """Simulated Cactus radio (LoRa telemetry)."""

 def __init__(self, port="/dev/ttyUSB0", baud=57600):
  self.port = port
  self.baud = baud
  self.connected = False
  self.freq_mhz = 915.0
  self.tx_power_dbm = 20
  self.air_data_rate_kbps = 9.6

 def connect(self) -> bool:
  self.connected = True
  return True

 def disconnect(self) -> None:
  self.connected = False

 def send(self, data: bytes) -> int:
  if not self.connected:
   raise IOError("Cactus not connected")
  return len(data)

 def recv(self, timeout_s: float = 1.0) -> bytes | None:
  if not self.connected:
   return None
  time.sleep(0.01)
  if random.random() < 0.3:
   return b"[RX] RSSI:-67dBm SNR:8.5 LEN:12"
  return None

 def set_freq(self, mhz: float) -> None:
  self.freq_mhz = mhz

 def set_power(self, dbm: int) -> None:
  self.tx_power_dbm = max(2, min(30, dbm))

 def get_stats(self) -> dict:
  return {
   "port": self.port,
   "baud": self.baud,
   "connected": self.connected,
   "freq_mhz": self.freq_mhz,
   "tx_power_dbm": self.tx_power_dbm,
   "air_data_rate_kbps": self.air_data_rate_kbps,
   "tx_count": random.randint(100, 5000),
   "rx_count": random.randint(100, 5000),
   "tx_err": random.randint(0, 3),
   "rx_err": random.randint(0, 2),
  }
