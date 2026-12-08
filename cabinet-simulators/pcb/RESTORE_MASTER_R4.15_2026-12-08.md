# RESTORE MASTER R4.15 — 2026-12-08 — Variant 2 placement base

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

## 5. C5/C6 copper-face underside direct-solder method — user clarification

The user clarified the intended mounting method:
- C5/C6 bodies lie flat underneath MAINBOARD.
- Their leads are bent flat and soldered directly to F.Cu surface copper lands/tracks.
- No B.Cu copper.
- No plated through-hole capacitor pads and no capacitor leads threaded through plated holes.
- No drilled lead holes are required; the intended interface is direct soldering to exposed F.Cu lands.

New reusable KiCad footprint:
`cabinet-simulators/pcb/footprints/CabinetSim_Custom.pretty/C_MPEM_4U7R20_100_UNDERBOARD_SOLDER_LANDS.kicad_mod`

Footprint has two F.Cu-only SMD lands, 2.4 × 3.0 mm, 20.0 mm pitch, with no drill definitions. Provisional placement study:
- C5 center (35.6,64.0), pads at (35.6,54.0) LINE_HOT and (35.6,74.0) LINE_HOT_AC.
- C6 center (35.6,92.0), pads at (35.6,82.0) LINE_COLD and (35.6,102.0) LINE_COLD_AC.
- Nominal body envelope X=25.8…45.4 mm; C5 Y=53…75 mm; C6 Y=81…103 mm.
- Slot 1 bare card-face datum leaves 1.0 mm nominal body clearance; CAB card facing-side parts/leads and insertion sweep still need verification.

Detailed record:
`C5_C6_COPPER_FACE_UNDERSIDE_SOLDER_MOUNT_STUDY_R0.1_2026-12-08.md`

The footprint is a library item only; it has not yet been placed on Variant 2. Existing R0.4 tracks for nets LINE_HOT, LINE_HOT_AC, LINE_COLD and LINE_COLD_AC are 0.20 mm and terminate at the original THT pads. They must be fully rerouted in Variant 2 to the new surface lands at >=1.00 mm width and with >=1.00 mm track-to-track edge clearance. Do not retain orphaned original segments or globally widen them.

The underside Z-stack remains a mechanical check: capacitor body, bent leads/solder fillets, chassis/floor, standoffs, wiring and service access. This check does not imply B.Cu or plated holes.

## 6. Status at R4.15

- Variant 1 R0.4 remains preserved unchanged.
- Variant 2 redesign direction is user-authorized.
- C5/C6 direct-solder copper-face mounting is now the selected method to evaluate; exact final placement and route are not yet accepted.
- New standalone no-drill footprint and mounting study are committed.
- No completed Variant 2 PCB routing is claimed.
- No KiCad DRC, 3D Viewer or physical fit/etch test is claimed.
- Do not use R0.4 for toner-transfer fabrication under the 1.00/1.00 mm requirements.
- Next: integrate the surface-land footprint into the Variant 2 placement, route the four affected nets and the remaining board connectivity, then complete geometry, DRC and assembly checks.


## 7. MAINBOARD Variant 2 placement base R0.1

New KiCad board:
`MAINBOARD_VARIANT_2_PLACEMENT_BASE_R0.1_2026-12-08.kicad_pcb`

New companion record:
`MAINBOARD_VARIANT_2_PLACEMENT_BASE_R0.1_2026-12-08.md`

The new PCB was derived from the preserved Variant 1 R0.4 file:
- source blob SHA: `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`;
- 38 footprints retained;
- board outline, mounting-hole candidates, slot connector locations and all other footprint placements retained as a starting point;
- C5/C6 replaced by the F.Cu-only direct-solder surface-land footprints at the coordinates documented above;
- all 763 inherited track segments removed;
- source contained zero vias; candidate contains zero vias;
- all net definitions and pad-net assignments retained.

Candidate PCB blob SHA at the first verification: `46391ba5484c29ecc7fdf943ab8dc8d28357e915`.

**This is an unrouted placement base, not a fabrication PCB.** No track segments remain; all nets need complete new single-sided routing. It is intentionally not suitable for printing or etching.

No KiCad CLI parse, DRC, 3D Viewer or physical fit test has been run. The file's structural text audit confirms 38 footprints, 0 track segments and 0 vias; this does not replace KiCad validation.
