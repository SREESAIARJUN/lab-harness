"""Simulated probe-rs backend for lab-harness."""

from __future__ import annotations

import random
from typing import Any


class SimProbe:
 """Simulated probe-rs debug probe (ST-Link / CMSIS-DAP / J-Link)."""

 def __init__(self, probe_id: str = "stlink_v2_1", target: str = "stm32h743"):
  self.probe_id = probe_id
  self.target = target
  self.connected = False
  self.halted = False
  self.flash_counter = 0
  self.halt_counter = 0
  self._regs: dict[str, int] = {}
  self._mem: dict[int, int] = {}

 def list_probes(self) -> list[dict[str, str]]:
  """Return available probes."""
  return [
   {"id": "stlink_v2_1", "vendor": "STMicroelectronics", "product": "ST-Link V2.1"},
   {"id": "cmsis_dap_0", "vendor": "ARM", "product": "CMSIS-DAP v2"},
  ]

 def connect(self) -> dict[str, Any]:
  self.connected = True
  self.halted = False
  self._regs = {
   "R0": 0x00000000, "R1": 0x20000100, "R2": 0x00000001,
   "R3": 0x000003E8, "R4": 0x08007C00, "R5": 0x00000000,
   "R6": 0x00000000, "R7": 0x00000000, "R8": 0x00000000,
   "R9": 0x00000000, "R10": 0x00000000, "R11": 0x00000000,
   "R12": 0x00000000, "SP": 0x20010000, "LR": 0x0800ABCD,
   "PC": 0x08007C00, "PSR": 0x01000000,
  }
  return {"status": "connected", "probe": self.probe_id, "target": self.target}

 def flash(self, elf_path: str) -> dict[str, Any]:
  self.flash_counter += 1
  size = random.randint(12_000, 30_000)
  return {
   "status": "ok", "elf": elf_path, "bytes_written": size,
   "sectors_erased": (size // 2048) + 1, "flash_count": self.flash_counter,
  }

 def reset(self) -> dict[str, Any]:
  self.halted = False
  self._regs["PC"] = 0x08000000
  self._regs["SP"] = 0x20010000
  return {"status": "reset", "pc": "0x08000000"}

 def halt(self) -> dict[str, Any]:
  self.halted = True
  self.halt_counter += 1
  self._regs["PSR"] = 0x01000000
  return {"status": "halted", "halt_count": self.halt_counter}

 def read_regs(self) -> dict[str, int]:
  if not self.halted:
   self.halt()
  regs = dict(self._regs)
  regs["R0"] = random.randint(0, 0xFFFF)
  regs["R1"] = random.randint(0x20000000, 0x20020000)
  regs["R3"] = random.randint(0, 0x1000)
  regs["PC"] = random.choice([0x08007C00, 0x08007C10, 0x08007C20, 0x0800ABCD])
  self._regs = regs
  return regs

 def write_reg(self, addr: int, val: int) -> dict[str, Any]:
  reg_map = {0xE000ED90: "CONTROL", 0xE000ED94: "FAULTMASK"}
  name = reg_map.get(addr, f"0x{addr:08X}")
  return {"status": "ok", "register": name, "value": f"0x{val:08X}"}

 def read_mem(self, addr: int, n: int = 16) -> dict[str, Any]:
  data = [random.randint(0, 255) for _ in range(min(n, 256))]
  return {"status": "ok", "address": f"0x{addr:08X}", "bytes": data, "length": len(data)}

 def step(self) -> dict[str, Any]:
  if not self.halted:
   self.halt()
  old_pc = self._regs["PC"]
  new_pc = old_pc + random.choice([2, 4])
  self._regs["PC"] = new_pc
  return {"status": "stepped", "old_pc": f"0x{old_pc:08X}", "new_pc": f"0x{new_pc:08X}"}

 def backtrace(self) -> dict[str, Any]:
  return {
   "status": "ok",
   "frames": [
    {"pc": "0x08007C00", "function": "main", "file": "src/main.c", "line": 42},
    {"pc": "0x08007C30", "function": "app_setup", "file": "src/app.c", "line": 15},
    {"pc": "0x08007C60", "function": "Reset_Handler", "file": "src/startup_stm32h743xx.s", "line": 88},
   ],
  }

 def swv_enable(self, port: int = 0) -> dict[str, Any]:
  return {"status": "ok", "swv_port": port, "baud": 115200, "encoding": "NRZ"}

 def __repr__(self) -> str:
  return f"SimProbe(id={self.probe_id}, target={self.target}, connected={self.connected})"
