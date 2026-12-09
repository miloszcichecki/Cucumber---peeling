# BAJA CV30M1960A — R0.45 audit checkpoint
Date: 2026-12-09 23:35 CET

## Source imported for continued engineering
- `BAJA_CV30M1960A_R045_ROUTED_CANDIDATE.kicad_pcb` — preserved unchanged from the project Library.
- `BAJA_R045_DRC.rpt` — preserved unchanged from the project Library.

These are review inputs only. R0.45 is **not fabrication-ready** and must not be used to etch/order a board.

## Verified DRC state
- 79 DRC violations in the supplied report.
- 36 unconnected-pad/track items.
- Physical copper/pad collisions between S2 and P1, including shorts between nets `IC1A_PLUS`, `FILTER_SW`, `TUBE_ATTEN`, `LEVEL_WIPER`, `LEVEL_TOP`, and `GND`.
- Footprint-library warnings for the custom `BAJA` library; the candidate uses custom draft THT footprints.
- The unconnected report includes open joins on +9V, GND, IC1A_FB, IC1A_PLUS, IC2A_PLUS, IC2B_MINUS, IC2B_OUT, IC3A_OUT, IC3A_PLUS, IC3B_OUT, IC4B_OUT, IC4B_PLUS, IN_SW, LED_SW, LEVEL_WIPER, MID_IN, MID_N1, Q1_S, TUBE_ATTEN, TUBE_SERIES, VBIAS, VBIAS_RAW, XLR2_PIN2 and XLR3_PIN3.

## Next required work
1. Keep the BAJA source schematic Rev.1 as electrical authority; do not infer missing connections from autorouter geometry.
2. Rebuild/verify the pin-to-pin netlist before repairing copper.
3. Move S2/P1 to non-overlapping THT positions and verify actual switch/pot lead geometry.
4. Repair every unrouted/open net using one copper layer only; do not add hidden jumpers or pretend airwires are connected.
5. Run KiCad ERC/DRC and netlist-equivalence checks; only a zero-unconnected, zero-short board can proceed to 1:1 mirrored copper and drill outputs.

## Repository integrity
This checkpoint preserves the R0.45 input and its actual DRC report. It does not claim that any routing repair or electrical validation has been completed.
