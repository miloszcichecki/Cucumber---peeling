# BAJA MASTER RESTORE — 2026-12-09 21:10

Restore branch: `restore/baja-master-20261209-2110`
Base commit: `cee1fdec97d23c4a8300c504509637a5faa605a0`

## Included work
- Active endpoint register retained at 172 rows / 68 references.
- Register-derived KiCad-style netlist R1 generated from 171 assigned terminals across 47 named nets; S1 lug 9 remains NC.
- Normalized endpoint CSV generated.
- Pad-to-net assignment table deduplicated and now matches all 172 register endpoints one-to-one, including P1 LEVEL and J3 XLR.
- Duplicate P1/J3 rows from an intermediate edit removed.

## Important status
The `.net` file is a register-derived export, not a netlist generated from a native KiCad schematic. The existing PCB remains a pad/placement draft with pads unassigned (net 0) and no routed copper. No fabrication release.

## Remaining gates
Native `.kicad_sch` reconstruction, KiCad-generated netlist comparison, exact S2 and pot footprints, C23/C24 polarity, PCB pad-net assignment, ERC/DRC, one-sided routing, and 1:1 fabrication outputs.
