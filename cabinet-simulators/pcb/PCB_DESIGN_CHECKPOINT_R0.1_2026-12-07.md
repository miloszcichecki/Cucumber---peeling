# PCB design checkpoint R0.1 — PSU + cabinet MAINBOARD

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
HEAD after this checkpoint: see branch head in GitHub.

## User-confirmed direction
- Proceed with two separate PCB design tracks: PSU board and cabinet MAINBOARD.
- PSU-to-MAINBOARD power connection is a 3-position THT screw terminal.
- Preserve the existing adjustable 3–12 V DC adapter (label: 1200 mA, 15 W); do not assume an unlabelled current-versus-voltage curve.
- System analogue rails remain provisionally +12 V / PWR_0V / −12 V.
- Do not purchase a converter or new PSU until the simultaneous load budget and noise requirements are calculated.

## New design documents
- `pcb/PSU_BOARD_ELECTRICAL_DESIGN_R0.1.md`
- `pcb/MAINBOARD_CABINET_BACKPLANE_DESIGN_R0.1.md`

## Mainboard baseline retained
- Four physical cabinet-card slots.
- Each card interface is 2×8; one row carries +12V, -12V, PWR_0V, TWIN_IN, TWIN_OUT, BASSMAN_IN, BASSMAN_OUT, AGND; other row NC.
- One 2P8T break-before-make selector for eight logical cabinet simulations.
- First dual card is Twin + Bassman; initial active selector positions 1 and 2.
- TLE2071AIP central input buffer, 1 MΩ input resistor.
- Keep the validated Twin/Bassman R0.7 networks and 680 Ω output isolators unchanged.
- No shared output buffer after selector.
- Keep AGND separate from PWR_0V; do not introduce a second uncontrolled bond.

## PSU / MAINBOARD terminal
- PSU output and MAINBOARD input: 3-position screw terminal, provisional 5.08 mm CAD pitch.
- Pin order on both boards: 1=+12V, 2=PWR_0V, 3=-12V.
- Final terminal order code/current rating and copper sizing remain subject to current budget and TME mechanical/datasheet checks.
- Adapter input is a separate 2-position terminal on PSU: VIN+, VIN−.
- No mains circuitry on PSU PCB.

## Open engineering gates
1. Calculate actual ±12 V load budget for first build and future planned simultaneous card inventory.
2. Select/validate negative-rail generation from the single DC adapter; switching noise and thermal performance are blockers.
3. Complete system AGND/PWR_0V single-point bond review across PSU, MAINBOARD, cards, jacks, shields and chassis.
4. Freeze exact screw-terminal parts, card sockets, selector harness connector and board mechanical outlines.
5. Create native KiCad schematics and PCB files; run ERC/DRC and routing review.
6. Generate 1:1 artwork, drill drawings and fabrication outputs only after ERC/DRC and mechanical checks pass.

## Status honesty
R0.1 documents define electrical partition and interfaces only. No native KiCad schematic, routed PCB, ERC/DRC PASS, toner-transfer artwork or fabrication-ready board is claimed. The runtime has no detected `kicad-cli`; use a KiCad-capable environment for authoritative ERC/DRC and fabrication export.
