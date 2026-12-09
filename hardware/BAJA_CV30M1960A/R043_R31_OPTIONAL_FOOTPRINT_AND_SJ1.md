# R31 and SJ1 — input shunt options

## Circuit nodes
Both options connect between `IN_SW` and `GND`.

- R31: 1M5 THT resistor footprint, DNP by default.
- SJ1: two-pad solder jumper, OPEN by default.

## Truth table

| R31 fitted | SJ1 | Result |
|---|---|---|
| DNP | Open | Normal final circuit (default) |
| 1M5 fitted | Open | Original Rev.1 input shunt restored |
| DNP | Closed | Input hard-shorted to ground; signal muted |
| 1M5 fitted | Closed | 1M5 resistor bypassed by short; input hard-shorted |

**Critical:** SJ1 closed does not substitute electrically for a 1M5 resistor. It is an optional hard short only. Label both pads on silkscreen/copper-side assembly drawing; do not bridge at assembly.
