# BAJA R0.4.3 — IC1a / IC2a and S2 source trace (corrected)

Source: recovered full Bajaman Rev.1 schematic (3934 × 1076 px), checked against the active endpoint register and the stage-1 electrical audit.

## Critical correction to the earlier version
The earlier text in this file incorrectly described IC2a as a unity follower and said IC2 pins 1 and 2 were tied. That is WRONG. **IC2a is an active shaping stage. IC2 pin 1 is not shorted directly to pin 2.** Its feedback network is R29=10k in parallel with C07=330p from pin 1 to pin 2. This corrected note supersedes the earlier follower claim.

## IC1a
- IC1 pin 3 = `IC1A_PLUS`: output of Q1 source coupling capacitor C02; R03=1M from this node to VBIAS; it is also S2 PRE throw.
- IC1 pin 1 = `IC1A_OUT`.
- IC1 pin 2 = `IC1A_FB`.
- R04=10k and C03=330p are in parallel between IC1A_OUT and IC1A_FB.
- The additional 3k3 / 27n bias-shaping branch is retained as separately represented in the active endpoint register and must be verified pin-by-pin against the original drawing before schematic freeze.

## IC2a active shaping stage
- IC2 pin 1 = `IC2A_OUT`; IC2 pin 2 = `IC2A_MINUS`; IC2 pin 3 = `IC2A_PLUS`.
- R29=10k and C07=330p are in parallel from IC2A_OUT to IC2A_MINUS.
- R06=3k3 connects SHAPE_N1 to IC2A_MINUS.
- C06=2n2 connects SHAPE_N1 to IC2A_PLUS.
- R07=1M connects IC2A_PLUS to VBIAS.
- C05=270n couples IC1A_FB to SHAPE_N1.
- Do not short IC2 pins 1 and 2.

## S2 selection and tube attenuation
- S2 PRE throw = `IC1A_PLUS` (the node after Q1 source coupling capacitor C02), not IC1A_OUT.
- IC1A_OUT → C08=1uF → R30=4k7 → `TUBE_ATTEN`.
- `TUBE_ATTEN` → R08=4k7 → VBIAS.
- S2 TUBE throw = `TUBE_ATTEN`.
- S2 common = `FILTER_SW` → C09=100nF → `FILTER_IN`.
- R09=15k connects FILTER_IN to VBIAS.

## Pin numbering
TL072 DIP-8: A output/inverting/non-inverting = pins 1/2/3; B output/inverting/non-inverting = pins 7/6/5; pin 4=V− (GND here); pin 8=V+ (+9V).

## Release hold
The schematic is now recovered, but the complete passive endpoint table still requires a final visual cross-check before native KiCad schematic generation. This note corrects the IC2a topology error; it does not by itself certify the entire netlist.
