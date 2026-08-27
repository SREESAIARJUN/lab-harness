"""Skill: Read Power Rail"""

Read voltage/current on a named rail.

```python
from instruments.bugbuster.client import BugBusterClient
bb = BugBusterClient()
reading = bb.read_channel("5v")
assert reading["voltage_v"] >= 4.75
```

Falls back to manual reading if BugBuster hardware is absent.
