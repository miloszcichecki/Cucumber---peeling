# Footprint assignment pass — 2026-12-10

Footprint assignments are now explicit in `FOOTPRINT_ASSIGNMENTS_R1.csv`.

Assigned THT footprints:
- IC1–IC4: DIP-8 socket, 7.62mm row spacing.
- R01–R30 and optional DNP R31: axial DIN0207, 7.62mm pitch (provisional body clearance).
- LED1: 3mm LED, 2.54mm pitch (provisional).
- C01–C22: generic 2.5mm radial THT footprint (provisional only; not production-frozen).
- Q1: TO-92 inline only for the verified Toshiba 2-5F1D lead order; purchased device must match.

Intentionally held rather than guessed:
- S1 Taiway 3P-1, S2 toggle, P1/P2 pots, J1/J2 jacks, J3 XLR, C23/C24 electrolytics.
- S1 requires measured/datasheet 3x3 terminal pitch; the 3x3 logical numbering alone does not establish physical pitch.
- C23/C24 polarity requires DC operating-point analysis.
- Exact models for panel hardware are not selected.

**Schematic closure status:** the current repo has no native `.kicad_sch`. The register-derived netlist and R045 PCB placement are not substitutes for a native schematic. R045 predates the latest MID node split and must not be sent to fabrication. The next valid closeout is to generate the native schematic from the reconciled pin-node register, run KiCad ERC, then update the board/netlist from that exact schematic.
