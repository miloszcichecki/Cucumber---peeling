# BAJA CV30M1960A — R0.4.5 THT placement audit
Date: 2026-12-09
Source branch: `restore/baja-master-20261209-r045-component-pcb`
Source file: `hardware/BAJA_CV30M1960A/BAJA_CV30M1960A_R045_THT_PLACEMENT.kicad_pcb`
Source blob: `7bdd37b1aac121b5d0854c6de4047c5ad8c6d14b`

## Correct target identified
This is the actual R0.4.5 THT component-placement board. It supersedes the earlier assistant's mistaken identification of a separate `R045_ROUTED_CANDIDATE` file from the Library as the working PCB. That separate file is not the R045 placement source and must not be used to continue this design.

## Machine inspection
- Board outline in source: 100 × 200 mm (provisional).
- Footprints: 68.
- Pads: 172.
- Net definitions (excluding net 0): 48.
- Copper track segments: 0.
- Vias: 0.
- Footprint families: `C_THT_DRAFT` × 24, `DIP8_THT_DRAFT` × 4, `HDR2_THT_DRAFT` × 2, `HDR3_THT_DRAFT` × 3, `LED_THT_DRAFT` × 1, `TO92_THT_DRAFT` × 1, `R_THT_DRAFT` × 31, `HDR9_THT_DRAFT` × 1, `S2_OFFBOARD_THT_DRAFT` × 1.

## Mechanical placement state
- S1 9-way off-board control header origin: (40, 121) mm.
- S2 3-way selector header origin: (72, 121) mm.
- P1 level-pot header origin: (62, 121) mm.
- P2 mid-pot header origin: (85, 121) mm.
- The previous R044 overlap between S1 pads 7–9 and S2 pads 1–3 is addressed in R045.
- P1 at (62,121) avoids the P2 footprint at (85,121) and S2 at (72,121) at the current 2.54 mm header pitch.

## Electrical pad-map comparison
The R045 board's 172 footprint pads were compared programmatically against `R043_PAD_TO_NET_ASSIGNMENT.csv`:
- Expected endpoints: 172.
- Extracted PCB endpoints: 172.
- Pad-reference/pad-number mismatches: 0.
- Extra PCB pads: 0.

This confirms that the PCB's pad-to-net labels match the current assignment CSV exactly. It does **not** independently prove that the assignment CSV itself is electrically correct against the schematic.

## Electrical / fabrication status
This file is a **placement candidate**, not a routed or fabrication-ready board. It contains 172 net-assigned through-hole pads but no copper tracks or vias. The generic `*_THT_DRAFT` footprints are placeholders, not validated physical footprints for the exact switches, potentiometers, connectors, or passive lead spans. The 100 × 200 mm outline is provisional and must be revisited for a compact pedal enclosure.

Do not generate fabrication artwork from this placement alone. Next steps are:
1. Confirm the full pad-to-node register against the corrected Rev.1 schematic and author-confirmed forum changes.
2. Replace generic footprints with physical, lead-spacing-correct THT footprints for resistors, capacitors, DIP-8 sockets, JFET, switches, pots, and connectors.
3. Review component spacing, board outline, mounting holes, jack/pot/switch harness, and service clearances.
4. Route one copper layer with no vias; preserve wide +9V/GND paths and home-etch clearances.
5. Import routing and run KiCad DRC plus independent netlist-equivalence checks.
6. Only after those pass, generate mirrored 1:1 copper and drill files.

## Placement inventory
See `BAJA_CV30M1960A_R045_PLACEMENT_COORDINATES.csv` for all 68 reference positions.


## Active routing workflow
GitHub Actions routing runs #40 and #41 were observed on 2026-12-09. Both completed KiCad installation, DSN export, Java setup and Freerouting download; autorouting was still running when this audit was updated. No DRC pass is claimed until the workflow finishes and its imported board/report are inspected.

## Superseded autoroute run #39 diagnostic
The archived output from Actions run #39 (head commit `85e8cbed05e06806cec0676232ca6e58bb0a4728`) was inspected. It is **not the current R045 board**: it predates the P1 correction and has P1 at (88,121) mm, overlapping P2 at (85,121) mm. Its report showed:
- 77 DRC violations.
- 38 unconnected items.
- Two shorts: LEVEL_TOP ↔ MID_IN and LEVEL_WIPER ↔ MID_IN.
- P1/P2 hole-to-hole and clearance violations.
- 68 missing-library warnings from the older `BAJA:` footprint nickname.

This explains the old DRC failure and must not be confused with the corrected R045 placement. Actions runs #40 and #41 use the corrected P1 origin (62,121) mm and the cleaned embedded footprint names. Their autoroute steps were still running at the time of this update; no post-correction DRC result is yet available.
