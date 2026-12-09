# BAJA R0.4.3 — S1 bypass critical correction and register audit

Checkpoint: `restore/baja-master-20261209-1830`

## Corrected S1 netlist truth

| Lug | Node | Bypass contact | Effect contact |
|---:|---|---|---|
| 1 | IN_JACK | open | 2–1 |
| 2 | IN_SW | 2–3 | 2–1 |
| 3 | GND | 2–3 | open |
| 4 | EFFECT_OUT | open | 5–4 |
| 5 | OUT_JACK | 5–6 | 5–4 |
| 6 | IN_JACK | 5–6 | open |
| 7 | GND | open | 8–7 |
| 8 | LED_SW | 8–9 | 8–7 |
| 9 | NC | 8–9 | open |

**No 3–6 jumper.** Any previous note claiming a 3–6 link is invalid. The circuit input is grounded in bypass, while the independent output pole connects input jack to output jack.

## Active pin register structural check

The active register contains the 67 fitted references:
- Q1: 3 physical pins.
- IC1–IC4: 32 DIP8 pins.
- S1: 9 lugs.
- S2: 3 logical contacts (not physical pad numbers).
- R01–R30: 60 resistor terminals.
- C01–C24: 48 capacitor terminals.
- P1/P2: 6 logical terminals.
- LED1: 2 terminals.
- J1/J2/J3: 7 connector terminals.

Total: 170 terminal rows.

## Additional electrical observations / holds

- IC1 pin 4=GND, pin 8=+9V; same supply convention for IC2–IC4.
- IC1b (pins 5/6/7) buffers VBIAS_RAW to VBIAS.
- IC3a and IC3b are followers; IC4b is a follower. IC2a is an active shaping stage, not a follower.
- S2 PRE throw = IC1A_PLUS; TUBE throw = TUBE_ATTEN; common = FILTER_SW. The physical S2 pad map remains open.
- P2 B25k correction is included; its three logical terminals are represented, but actual footprint pin numbers remain pending exact part.
- C23/C24 are output coupling capacitors; polarity remains on hold.

## Release status

This is a schematic topology / logical pin map audit, not a verified Vero copper map. R03 remains a source-transfer geometry file with cuts but no components, pads, or nets. The corrected Vero image-to-strip/hole/cut transcription is still required before generating a PCB that can truthfully be called reconstructed from the original Vero layout.
