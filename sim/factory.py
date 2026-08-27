"""Factory functions for sim backends."""

from __future__ import annotations

from sim.probe import SimProbe
from sim.serial import SimSerial
from sim.bugbuster import SimBugBuster
from sim.linux import SimLinuxHost


def make_probe(target_name: str) -> SimProbe:
 target_map = {"stm32-fc": "stm32h743", "stm32g4": "stm32g474", "esp32": "esp32s3"}
 target = target_map.get(target_name, target_name)
 return SimProbe(target=target)


def make_serial(port: str, baud: int) -> SimSerial:
 return SimSerial(port=port, baud=baud)


def make_bugbuster() -> SimBugBuster:
 return SimBugBuster()


def make_linux_host(hostname: str) -> SimLinuxHost:
 return SimLinuxHost(hostname=hostname)


def get_default_targets() -> dict:
 return {
  "stm32-fc": {
   "probe": make_probe("stm32-fc"),
   "serial": make_serial("/dev/ttyACM0", 115200),
   "bugbuster": make_bugbuster(),
  },
  "pi5-fc": {
   "linux": make_linux_host("pi5.local"),
   "bugbuster": make_bugbuster(),
  },
  "rk3588-fc": {
   "linux": make_linux_host("rk3588.local"),
   "bugbuster": make_bugbuster(),
  },
 }
