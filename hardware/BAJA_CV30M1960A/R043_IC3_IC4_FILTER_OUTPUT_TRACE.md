# BAJA R0.4.3 — IC3a / IC4a / IC4b filter and buffer trace

Source: complete Rev.1 schematic image (3934×1076), right-hand speaker-response filter section.

## S2 filter input and IC3a buffer

- S2 common → C=100n series → `FILTER_IN`.
- `FILTER_IN` → R=15k → VBIAS.
- `FILTER_IN` → R=12k → `FILTER_N1`.
- `FILTER_N1` → C=6n8 → GND.
- `FILTER_N1` → R=12k → `IC3A_PLUS`.
- `IC3A_PLUS` → C=820p → VBIAS.
- `IC3 pin 3` = `IC3A_PLUS`.
- IC3a is a unity buffer: IC3 pin 1 output is tied directly to IC3 pin 2 inverting input. `IC3A_OUT` is IC3 pin 1/2.

## Mid-peaking network between IC3a and IC4a

- `IC3A_OUT` → R12=12k series → `MID_IN` (author/user correction graphic; supersedes old 15k draft value).
- `IC3A_OUT` → C=33n → `MID_N1`.
- `MID_N1` → R=5k6 → VBIAS.
- `MID_N1` → C13=33n → `MID_IN`.
- P2=25kB rheostat is connected between `IC3A_OUT` and `MID_IN`; its wiper is strapped to the `MID_IN` end (logical pins P2.1=IC3A_OUT, P2.2/P2.3=MID_IN). Exact physical pot pin numbering awaits selected part.
- `MID_IN` → R=12k → `IC4_N1`.
- `IC4_N1` → C=6n8 → GND.
- `IC4_N1` → R=12k → `IC4A_PLUS`.
- `IC4A_PLUS` → C=820p → VBIAS.
- IC4 pin 3 = `IC4A_PLUS`.

## IC4a active filter

- IC4 pin 1 = `IC4A_OUT`.
- IC4 pin 2 = `IC4A_MINUS`.
- R=15k from IC4A_MINUS to IC4A_OUT.
- Lower feedback branch: C=22n from IC4A_MINUS to `IC4_FB_MID`; R=6k8 from IC4_FB_MID to VBIAS; C=22n from IC4_FB_MID to IC4A_OUT.
- Thus the two 22n capacitors and 6k8 form the frequency-dependent branch in parallel with the 15k feedback resistor. The 6k8 is a separate required component; do not omit it.

## IC4b buffer and RC coupling

- IC4A_OUT → C=220n series → `IC4B_PRE`.
- `IC4B_PRE` → R=1k → `IC4B_OUT`.
- `IC4B_PRE` → C=330n series → `IC4B_PLUS`.
- `IC4B_PLUS` → R=27k → VBIAS.
- IC4 pin 5 = `IC4B_PLUS`.
- IC4b is a unity buffer: IC4 pin 7 output tied directly to IC4 pin 6 inverting input. `IC4B_OUT` = IC4 pin 6/7 and feeds the 1k leg, plus the 1uF coupling to IC3b and LEVEL control (see balanced output trace).

## Corrections to previous draft

- IC3a is a unity buffer; do not treat it as a non-unity active filter.
- IC4a is the active feedback filter with 15k || (22n–6k8–22n) network.
- IC4b is a unity buffer after 220n / 1k / 330n network.
- All numeric node IDs remain pending final merge with the full component pin table and corrected Vero strip map.
