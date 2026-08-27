"""Skill: Capture Logic Trace"""

Capture a logic-analyzer trace via BugBuster MCP.

```python
from instruments.bugbuster.client import BugBusterClient
bb = BugBusterClient()
bb.la_capture(channels=[0,1], rate_hz=1_000_000, depth=100_000)
```
