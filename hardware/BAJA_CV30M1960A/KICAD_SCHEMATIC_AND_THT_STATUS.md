# BAJA THT footprints and KiCad schematic status

Branch: `rebuild/baja-cv30m1960a-schematic-first`

## Added now
- `BAJA_THT.pretty/R_Axial_DIN0207_P7.62mm_Horizontal.kicad_mod`
- `BAJA_THT.pretty/C_Radial_D5.0mm_P2.50mm.kicad_mod`
- `BAJA_THT.pretty/DIP-8_W7.62mm.kicad_mod`
- `BAJA_THT.pretty/LED_D3.0mm_P2.54mm.kicad_mod`
- `fp-lib-table`
- `FOOTPRINT_ASSIGNMENTS_DRAFT.csv`

## Important mechanical limits
Only generic passive footprints and standard DIP-8 socket/3mm LED footprints are assigned. The resistor/capacitor dimensions are provisional because exact purchased component series are not yet selected. Do not send these footprints to fabrication without checking actual lead pitch and body clearances.

S1 Taiway FS 3P-1, S2 toggle, P1/P2 pots, Q1 exact package, J1/J2 jacks, J3 XLR, and C23/C24 remain intentionally unassigned. Assigning generic footprints to these would risk unusable hardware or reversed electrolytics.

## Schematic status
The register-derived netlist is still not safe to promote into a native source schematic: the R12/R14 mid-network reference conflict remains open, and the complete 170+ terminal table has not had an independent endpoint-by-endpoint audit. The current XML netlist is retained as a draft for comparison only. No fake/empty `.kicad_sch` is being represented as a completed circuit diagram.

## Next mandatory steps
1. Resolve R12/R14 against the author correction and original source.
2. Independently validate all IC/passive/switch/jack endpoints.
3. Build the native KiCad schematic from the reconciled connectivity.
4. ERC; assign exact footprints for all selected physical parts.
5. Then create a fresh single-sided PCB and run DRC.
