# MASTER RESTORE — BAJA CV30M1960A
Created: 2026-12-10
Restore branch: `restore/MASTER-2026-12-10-BAJA-CV30M1960A`
Frozen source branch: `rebuild/baja-cv30m1960a-schematic-first`
Frozen HEAD: `e126ee16e407b5136c0e2b60ec952a45727a9519`

This branch is a no-touch recovery point at the exact working HEAD above. Continue development only on the rebuild branch. To restore the working branch to this point, create a new branch from this restore branch or reset only after explicit confirmation.

Included at freeze:
- BAJA R043 register and register-derived netlist
- R045 component-placement PCB candidate
- THT generic footprint library and footprint assignment draft
- KiCad GitHub Actions validation workflow and structural validator
- R12/P2 MID node correction in the active register

Known limitations at freeze:
- No native `.kicad_sch` exists in the repository.
- R045 is placement-only and predates the latest MID node correction; it is not routed or fabrication-ready.
- Physical footprint selections for S2, P1/P2, J1/J2/J3, and Q1's purchased manufacturer variant remain unresolved.
- C23/C24 polarity and DC operating points remain unresolved.
- Structural validation is not electrical ERC.
