# BAJA CV30M1960A R0.4.3 — off-board controls / cable pad interface

Decision recorded 2026-12-09 from the user's clarification:

**S1 (3PDT footswitch), S2 (PRE/TUBE toggle), P1 (LEVEL), and P2 (MID) are not mounted on the PCB.** They are external chassis-mounted parts connected by wires. The PCB carries only through-hole solder pads for those wires. Do not select or create direct-mount switch or potentiometer footprints, and do not reserve board space for their bodies.

## PCB interface pads

Use simple, clearly labelled through-hole wire pads / pad rows. The current assigned pad nets in `BAJA_CV30M1960A_R043_THT_PLACEMENT_DRAFT.kicad_pcb` already express the intended electrical endpoints; preserve these net assignments when converting the generic header patterns into labelled wire-pad groups.

### S1 — external 9-lug 3PDT footswitch
The PCB pads are numbered to match the physical Taiway terminal-side lug numbers:
| PCB pad | External S1 lug | Net |
|---:|---:|---|
| 1 | 1 | IN_JACK |
| 2 | 2 | IN_SW |
| 3 | 3 | GND |
| 4 | 4 | EFFECT_OUT |
| 5 | 5 | OUT_JACK |
| 6 | 6 | IN_JACK |
| 7 | 7 | GND |
| 8 | 8 | LED_SW |
| 9 | 9 | NC |

No PCB-mounted switch. No link between lugs 3 and 6.

### S2 — external SPDT PRE/TUBE toggle
Three cable pads, labelled by function (not by assumed physical switch lug numbering):
- PRE → IC1A_PLUS / PRE OUT.
- COM → FILTER_SW / input of the 100n tube-filter capacitor.
- TUBE → TUBE_ATTEN / junction of series 4k7 and shunt 4k7 to VBIAS.

The actual physical terminal numbering depends on the purchased toggle; connect by function after continuity-testing the switch.

### P1 — external LEVEL potentiometer
Three cable pads preserve the existing register mapping:
- LEVEL_TOP
- LEVEL_WIPER
- GND

### P2 — external MID potentiometer
Three cable pads preserve the existing register mapping:
- IC3A_OUT
- MID_IN (wiper / strapped end)
- MID_IN (other end)

P2 is 25kB rheostat with wiper strapped to the MID_IN end, per the corrected mid-network design. Keep the two MID_IN endpoints electrically common as specified.

## PCB implementation rules
- THT wire pads only; no switch or potentiometer body footprints.
- Use robust pad sizes and spacing suitable for hand-soldered insulated hookup wire; keep labels readable and include S1 lug numbers / S2 function names / P1-P2 signal names.
- Preserve the existing net names and electrical connectivity.
- Do not silently alter circuit values, switch logic, or pot wiring.
- The board remains single-sided copper for toner transfer; no vias and no top-copper routing.
- This note supersedes any earlier draft wording that called for exact physical switch/pot footprints. J1/J2/J3 connectors are a separate question and are not changed by this decision.
