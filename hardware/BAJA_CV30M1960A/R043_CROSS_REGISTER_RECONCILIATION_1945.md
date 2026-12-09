# R043 — cross-register reconciliation 19:45

Compared active pin-node register, physical pin map, component inventory and R03 KiCad transfer.

## Corrections applied
1. Q1 net labels normalized to Q1_G and Q1_S to match the physical pin map. Toshiba 2SK117 2-5F1D physical pin assignment remains D=1 (+9V), G=2 (Q1_G), S=3 (Q1_S).
2. S2 common corrected to FILTER_SW. FILTER_IN is the downstream side of C09; it must not be used as the S2 common net. The intended path is S2 COM (FILTER_SW) -> C09 -> FILTER_IN.
3. Removed SJ1 from the component inventory. It was an unapproved solder-jumper concept that would hard-short IN_SW to GND when closed. It is not the R31 restoration component and must not be placed.
4. R31 remains a two-pad THT optional 1M5 restoration resistor, pad1=IN_SW, pad2=GND, DNP by default.

## Findings still blocking physical PCB routing
- The R03 board file has only 45 copper strip segments, board outline and two text labels. It contains zero footprints, zero pads, zero net declarations and zero net-assigned tracks.
- S1 is the off-board Taiway footswitch; board connector implementation is not defined.
- S2 physical model/pad numbering remains unresolved.
- P1/P2 physical potentiometer models and pin orientation remain unresolved.
- J1/J2/J3 board-side terminal footprints remain unresolved.
- C23/C24 polarity and rated voltage remain unresolved.
- Source pin register itself is not a complete validated netlist: component terminal map has unresolved source/physical mapping issues and requires source schematic cross-check.

This checkpoint corrects cross-file contradictions only. It does not claim footprints placed, tracks routed, or DRC passed.
