# RESTORE MASTER R4.13 — 2026-12-08 — MAINBOARD Variant 2 kickoff

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Previous restore: `RESTORE_MASTER_R4.12_2026-12-08.md`
Electrical baseline / preserved Variant 1 PCB: `MAINBOARD_4SLOT_MOUNTING_CANDIDATE_R0.4.kicad_pcb`
Variant 1 PCB blob SHA: `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`

## 1. User decision recorded in this checkpoint

- Existing MAINBOARD R0.4 is retained untouched as **Variant 1**.
- A separate **Variant 2** will be developed from the same electrical reference, with a new placement and routing plan for home toner-transfer fabrication.
- Variant 2 minimum F.Cu track width: **1.00 mm**.
- Variant 2 minimum track-to-track copper edge gap: **1.00 mm**.
- No B.Cu, vias, wire jumpers, topology changes or unapproved connector substitutions.
- C5/C6 mounted underside and lying flat is an allowed option to evaluate, not a selected design.

## 2. New engineering record

`MAINBOARD_VARIANT_2_REDESIGN_KICKOFF_R0.1_2026-12-08.md`

This record captures the variant split, design order, connector/selector constraints, underside capacitor evaluation gate and PCB release criteria.

## 3. Source integrity

The R0.4 PCB remains unchanged at blob SHA `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`. It must not be overwritten or deleted. Variant 2 must be stored under a new filename.

## 4. Electrical/mechanical constraints carried forward

- Four CAB card slot center planes: X=24.0, 50.6, 77.2, 103.8 mm; Y=137 mm.
- CAB card edge/insertion path local MAINBOARD height limit: 16.0 mm including physical protrusions.
- Exactly one external physical 1P8T selector.
- Two physically separate four-signal sockets on MAINBOARD feed that one selector; eight outputs remain electrically independent.
- PWR_0V and AGND remain separate.
- Current real connector candidate remains Amphenol FCI 75869-130LF with 71600-104LF mating receptacle, not yet approved/placed.
- Rotated inter-slot connector placements remain geometry studies only; Slot 2/4 rear-bypass routes and all shared rails remain to be demonstrated.

## 5. C5/C6 underside option

No underside mounting is accepted until the bottom Z-stack is measured: enclosure floor, standoffs, mounting hardware, capacitor body, lead/solder protrusion, wiring and service access. Bottom-side component mounting does not authorize B.Cu copper.

## 6. Status at R4.13

- Variant 1 preserved.
- Variant 2 redesign direction documented and user-authorized.
- No new routed PCB candidate has yet been created.
- No KiCad DRC, 3D Viewer or physical fit/etch test is claimed.
- Do not use R0.4 for toner-transfer fabrication under the 1.00/1.00 mm requirements.
- Next: build the Variant 2 block/placement candidate, then route from the preserved netlist under the locked fabrication rules. Record any impossible corridors rather than relaxing the rules.
