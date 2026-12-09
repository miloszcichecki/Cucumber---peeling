# BAJA R0.4.3 — IC1a / IC2a / S2 corrected pin-to-node trace

Source: complete Rev.1 schematic image (3934×1076), not a partial crop.

## IC1a — non-inverting gain stage and PRE OUT

- C2 1uF output from Q1 source node → `IC1A_PLUS`.
- `IC1A_PLUS` → IC1 pin 3, R=1M to VBIAS, and S2 PRE throw.
- Thus labelled PRE OUT is IC1a pin 3 input node, **not** Q1 source before C2 and not IC1a output.
- IC1a pin 1 = `IC1A_OUT`.
- R=10k and C=330p are in parallel from IC1 pin 1 to IC1 pin 2.
- IC1 pin 2 node also connects to R=3k3 leading to the IC1/IC2 shaping network.
- IC1a is not a unity follower.

## IC2a — shaping network

- IC1 pin 2 / `IC1A_FB` connects to one end of C=270n.
- Other end of C=270n = `SHAPE_N1`.
- `SHAPE_N1` connects to:
  - R=3k3 to IC2 pin 2 (inverting input);
  - C=2n2 to IC2 pin 3 (non-inverting input);
  - R=3k3 branch toward the 27n-to-VBIAS leg (the 27n and 3k3 form the separate bias-side branch shown at left of the junction).
- IC2 pin 3 also has R=1M to VBIAS.
- IC2 pin 1 output feeds IC2 pin 2 through R=10k in parallel with the upper small capacitor shown in the schematic (value 330p).
- Therefore IC2a is an active shaping stage, not a unity follower. Its output and feedback branch must remain distinct from IC1A_FB.

## S2 and tube output

- IC1 pin 1 output → C=1uF → R=4k7 → `TUBE_ATTEN`.
- `TUBE_ATTEN` → R=4k7 → VBIAS.
- `TUBE_ATTEN` → S2 TUBE throw.
- `IC1A_PLUS` → S2 PRE throw.
- S2 common → C=100n series → `FILTER_IN`.
- `FILTER_IN` → R=15k → VBIAS.

## Corrected errors in previous traces

- PRE OUT is IC1 pin 3 node after the second 1u coupling capacitor.
- IC2a is not a follower.
- Do not connect IC2 pin 1 directly to pin 2; feedback is via 10k and the small capacitor.
- The previous guessed 27n/2n2/3k3 junction wording is superseded by this full-page topology trace; verify exact node identity against the corrected Vero before final numeric node IDs.
