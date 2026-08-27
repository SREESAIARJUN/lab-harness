# Arm Permit Skill

Confirm whether motors may be armed.

## Preconditions (ALL must pass)
1. `safety.yaml motor_inhibit.hardware_pin` reads HIGH.
2. `safety.yaml motor_inhibit.software_flag` is `true`.
3. Human has spoken the exact `motor_inhibit.human_phrase`.

## Actions
- Read `hardware_pin` GPIO level via `backends/mcu/gpio_read` or `gpioinfo`.
- Compare to `safety.yaml motor_inhibit.hardware_pin`.
- Request the human phrase.
- Return `ARM_PERMITTED` or `ARM_DENIED: <reason>`.

## Enforcement
Never return `ARM_PERMITTED` unless all three gates are active.
