# BAJA R0.4.3 — IC1a / IC2a / S2 corrected pin-to-node trace

Source: complete Rev.1 schematic image (3934×1076).

## IC1a — non-inverting gain stage and PRE OUT

- Q1 source node → C2 1uF → `IC1A_PLUS`.
- `IC1A_PLUS` → IC1 pin 3, R=1M to VBIAS, and S2 PRE throw.
- Labelled PRE OUT is IC1a pin 3 input node, not Q1 source before C2 and not IC1a output.
- IC1a pin 1 = `IC1A_OUT`.
- R=10k and C=330p are in parallel from IC1 pin 1 to IC1 pin 2.
- IC1 pin 2 node also branches through R=3k3 in series with C=27n to VBIAS.

## IC2a — active shaping stage

- IC1 pin 2 / `IC1A_FB` → C=270n → `SHAPE_N1`.
- `SHAPE_N1` → R=3k3 → IC2 pin 2 (inverting input).
- `SHAPE_N1` → C=2n2 → IC2 pin 3 (non-inverting input).
- IC2 pin 3 → R=1M → VBIAS.
- IC2 pin 1 output → R=10k in parallel with C=330p → IC2 pin 2.
- IC2a is an active stage with frequency-dependent feedback; it is not a unity follower and IC2 pins 1 and 2 are not directly shorted.
- The upper feedback pair (10k and 330p) runs from IC2 pin 1 to IC2 pin 2. The 3k3 from SHAPE_N1 runs to IC2 pin 2. The 27n/3k3 series branch from IC1A_FB goes to VBIAS.

## Tube OUT attenuator and S2

- IC1 pin 1 output → C=1uF → R=4k7 → `TUBE_ATTEN`.
- `TUBE_ATTEN` → R=4k7 → VBIAS.
- `TUBE_ATTEN` → S2 TUBE throw.
- `IC1A_PLUS` → S2 PRE throw.
- S2 common → C=100n series → `FILTER_IN`.
- `FILTER_IN` → R=15k → VBIAS.

## Superseded errors

Earlier notes incorrectly put PRE at the Q1 source-side node and treated IC2a as a follower. Both are wrong. This full-page topology trace is the current authority for this block; the corrected Vero row/cut map remains the independent check before numeric net IDs are frozen.
