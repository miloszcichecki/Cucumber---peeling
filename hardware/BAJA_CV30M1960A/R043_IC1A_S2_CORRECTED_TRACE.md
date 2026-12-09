# BAJA R0.4.3 — corrected IC1a / S2 trace from full Rev.1 schematic

Source image: `Baja CV30M1960A tube driven cabinet simulator rev 1 060418.GIF` (3934×1076), full page, cross-checked against the supplied Vero layout and Bajaman correction notes.

## PRE node and IC1a

- Q1 source node → C2 1uF → `IC1A_PLUS`.
- `IC1A_PLUS` connects to IC1 pin 3 (TL072 A non-inverting input), Rbias 1M to VBIAS, and the S2 PRE throw.
- This is the schematic's labelled PRE OUT node.
- IC1a pin 1 output = `IC1A_OUT`.
- IC1a feedback: pin 1 to pin 2 through R=10k in parallel with C=330p.
- IC1a pin 2 feedback node also connects through R=3k3 to the junction of C=270n and R=3k3 in the IC2a shaping network.
- The IC1a feedback/input network is not a unity follower: it is a non-inverting gain stage with 10k feedback and 3k3 reference leg, with 330p across the 10k.

## Tube OUT attenuator and S2

- IC1a pin 1 output → C=1uF series → R=4k7 series → `TUBE_ATTEN`.
- `TUBE_ATTEN` → R=4k7 → VBIAS.
- `TUBE_ATTEN` is the S2 TUBE throw.
- S2 PRE throw = `IC1A_PLUS` (not the Q1 source node before C2, and not IC1A_OUT).
- S2 common → C=100n series → `FILTER_IN`.
- `FILTER_IN` → R=15k → VBIAS.
- S2 is an SPDT ON-ON selector, choosing the preamp-input-derived PRE node or the attenuated IC1a output, then feeding the speaker-response filter.

## IC2a mid-peaking network

- IC1a pin 2 / `IC1A_FB` → C=270n → `SHAPE_N1`.
- `SHAPE_N1` connects to R=3k3 to IC2a pin 2 (IC2 pin 2), and C=27n to VBIAS.
- IC2a pin 1 output is connected directly to IC2a pin 2 (voltage follower).
- IC2a non-inverting input pin 3 connects to `SHAPE_N1` through C=22n? The source image must be read with the complete lower IC2a branch: the visible lower capacitor is 22n and ties the 3k3/270n junction to IC2a pin 3. IC2a pin 3 also has R=1M to VBIAS.
- IC2a output drives the IC1a reference/feedback shaping node as drawn; do not model IC2a as an independent standalone follower input.

**Hold for the next exact endpoint pass:** IC2a lower branch node is confirmed as the 270n / 3k3 / 22n junction, but the 27n-to-VBIAS and IC2a pin-3 junction should be checked against the full image and Vero strips before assigning a numeric node. The image shows a 27n capacitor from the 3k3/270n junction to VBIAS and a 1M from IC2a pin 3 to VBIAS.

## Corrected claims superseded

The earlier trace that called PRE the Q1 source-side coupling-capacitor output is wrong. The correct PRE OUT is IC1a pin 3 node after the second 1uF coupling capacitor and 1M VBIAS resistor. This full-page source trace supersedes that earlier statement.
