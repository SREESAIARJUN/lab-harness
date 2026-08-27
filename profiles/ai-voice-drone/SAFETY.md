# AI Voice-Control Drone — Safety Rules

These rules are enforced in code (`safety.yaml` + skills) and mirrored here
so any engineer reading the repo sees the same truth.

## Non-negotiables

1. **Motors stay inhibited in the lab** unless all three gates pass:
 - hardware inhibit pin reads HIGH
 - software flag is set
 - human has spoken the exact confirmation phrase

2. **Rail bring-up is ordered and current-checked**: 3V3 → 5V → VBAT.
 Each rail must read inside its voltage window for `check_current_s` before
 the next rail is enabled.

3. **No standalone arm/disarm/kill tool exists** in this harness.

4. **Calibration start is human-gated**. The agent may prepare calibration
 data but must not start without explicit confirmation.

5. **Lab mode is always the default**. Flight mode requires the human phrase.

6. **All runs are evidence-committed**: JSONL + traces + reproduce.sh + git.

## Physical evidence still required

- Motor order/direction with props removed
- Thrust stand data (current, sag, temperature, vibration, T/W ratio)
- RC loss / kill-switch behaviour
- Gimbal motion limits
- PID tuning on real airframe

Nothing in software replaces these gates.
