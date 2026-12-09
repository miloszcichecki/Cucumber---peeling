# BAJA CV30M1960A — R03 Vero transfer artifact

**Status: engineering transfer draft; NOT released for fabrication.**

This revision creates an editable KiCad board representation and two 1:1 print files from the supplied Rev.1 Vero layout/cut-map. It is a faithful stripboard topology transfer, not a newly optimized PCB and not yet a schematic/netlist-equivalent board.

## Geometry
- 19 columns × 26 rows (A–Z), 2.54 mm pitch.
- 55.88 × 73.66 mm nominal board outline.
- Drill template: 0.9 mm nominal holes at the full 2.54 mm grid, with cuts marked by crosses.
- Single copper side represented on B.Cu; 1.65 mm strip width; cut gaps 1.44 mm wide.

## Cut schedule
| Row | Cut columns |
|---|---|
| A | 16 |
| B | — |
| C | — |
| D | 14 |
| E | — |
| F | 8 |
| G | 9 |
| H | 8, 12, 17 |
| I | 5 |
| J | 4 |
| K | 8 |
| L | 8, 14 |
| M | 8 |
| N | 8 |
| O | — |
| P | 11, 17 |
| Q | 8 |
| R | 8 |
| S | 8, 13 |
| T | 8, 13 |
| U | 13 |
| V | — |
| W | 8 |
| X | 10 |
| Y | 10, 15 |
| Z | 4, 8, 13 |

## Files
- `hardware/BAJA_CV30M1960A/BAJA_CV30M1960A_VERO_TRANSFER_R03.kicad_pcb`
- `fab/BAJA_CV30M1960A_COPPER_1to1_MIRRORED_R03.pdf`
- `fab/BAJA_CV30M1960A_DRILL_TEMPLATE_1to1_R03.pdf`
- `tools/generate_baja_vero_transfer.py`

## Remaining engineering gates
1. Transcribe the full Rev.1 schematic pin-by-pin and reconcile each net against the Vero topology.
2. Verify author-confirmed forum corrections against the original posts (including the 1M5 omission, 5k6 change, S2 PRE OUT row G, and LED resistor value).
3. Add component footprints/placement and create a true schematic-linked KiCad PCB; this transfer artifact currently has no assigned electrical nets.
4. ERC/DRC, netlist equivalence, clearance, thermal-transfer, print-scale, polarity and phantom-power voltage-rating checks.
5. Generate final manufacturing PDFs/Gerbers only after those checks pass.

**Print instruction:** print PDF at 100% / actual size, disable fit-to-page, and measure the 50 mm scale bar. The copper PDF is mirrored. Compare every cut against the supplied author's Vero cut map before etching.
