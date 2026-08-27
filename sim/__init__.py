"""Simulation/stub backends for lab-harness.

All classes return realistic fake data so the full harness can be
developed, tested, and demonstrated without any physical hardware attached.
"""

from __future__ import annotations

from sim.probe import SimProbe
from sim.serial import SimSerial
from sim.bugbuster import SimBugBuster
from sim.linux import SimLinuxHost
from sim.factory import (
 make_probe,
 make_serial,
 make_bugbuster,
 make_linux_host,
 get_default_targets,
)

__all__ = [
 "SimProbe",
 "SimSerial",
 "SimBugBuster",
 "SimLinuxHost",
 "make_probe",
 "make_serial",
 "make_bugbuster",
 "make_linux_host",
 "get_default_targets",
]
