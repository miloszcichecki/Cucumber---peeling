# BAJA R0.4.3 — IC1a / IC2a and S2 source trace

Source: supplied Rev.1 schematic, middle-left section around IC1a, IC2a and S2. Corrected PRE OUT routing cross-checked with Bajaman's 11 Apr 2018 post (PRE OUT to Vero row G).

## Nodes and endpoints

- `JFET_OUT`: Q1 source-side 1uF coupling capacitor output; connects IC1a non-inverting input (IC1 pin 3), R3 1M to VBIAS, and the S2 PRE throw (corrected Vero row G).
- `IC1A_OUT`: IC1 pin 1 output; connects one side of feedback R4 10k and C3 330p in parallel, and C5 1uF output coupling capacitor.
- `IC1A_FB`: IC1 pin 2 inverting input; connects other ends of R4 10k and C3 330p in parallel, and the upper terminal of C4 270n.
- `IC2A_FB`: IC2 pin 2 inverting input; connected to IC2 pin 1 output (voltage follower) and one terminal of R5 3k3.
- `IC2A_PLUS`: IC2 pin 3 non-inverting input; connected to C6 2n2 and R6 1M to VBIAS.
- `SHAPE_N1`: junction of C4 270n, R5 3k3 and C6 2n2.
- C4 270n is between IC1A_FB and SHAPE_N1.
- R5 3k3 is between SHAPE_N1 and IC2A_FB.
- C6 2n2 is between SHAPE_N1 and IC2A_PLUS.
- R6 1M is between IC2A_PLUS and VBIAS.
- IC2a is a unity-gain follower: IC2 pin 1 connected directly to IC2 pin 2.

## S2 selection and tube attenuation

- S2 PRE throw is `JFET_OUT`, not IC1A_OUT. This is the corrected row-G connection.
- IC1A_OUT → C5 1uF → R7 4k7 → `TUBE_ATTEN`.
- `TUBE_ATTEN` → R8 4k7 → VBIAS.
- S2 TUBE throw = `TUBE_ATTEN`.
- S2 common = `S2_OUT` → C7 100n → first tube-filter node, which has R9 15k to VBIAS.
- Therefore S2 selects between JFET_OUT (PRE) and the attenuated IC1a output (TUBE), then feeds the 100n tube-filter coupling capacitor.

## Important correction to earlier candidate netlist

The earlier draft incorrectly treated PRE as IC1A_OUT and misrepresented the IC1a/IC2a shaping network (including 27n where the schematic shows 270n and 2n2). Those earlier guessed node connections must not be used. This trace supersedes them for this block only.

## Pin numbering

TL072/OPA2134 dual op-amp DIP-8 standard:
- A: pin 1 OUT, pin 2 IN−, pin 3 IN+.
- B: pin 7 OUT, pin 6 IN−, pin 5 IN+.
- pin 4 V− (ground in this single-supply schematic), pin 8 V+ (+9V).
