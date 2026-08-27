"""Skill: Flash STM32 Flight Controller"""

Flash firmware to the STM32 FC via probe-rs.

```bash
probe-rs run --chip stm32f407vetx build/fw.elf
```

Requires: ST-Link connected, motor inhibit active.
Post: verify via serial monitor.
