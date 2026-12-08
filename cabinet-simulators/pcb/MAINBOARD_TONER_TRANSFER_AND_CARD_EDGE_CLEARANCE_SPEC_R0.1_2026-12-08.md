# MAINBOARD TONER-TRANSFER + CARD-EDGE CLEARANCE SPEC R0.1 — 2026-12-08

Repository: miloszcichecki/Cucumber---peeling
Working branch: cab-fender-twin-bassman
Baseline restore: 8bc563e3f92c66db2601b6f66a813659fc90d7fc
Updated latest restore record commit: ca31ed250080d883e5bd2a46a781dffa8baa9bf2
Electrical PCB baseline: cabinet-simulators/pcb/MAINBOARD_4SLOT_MOUNTING_CANDIDATE_R0.4.kicad_pcb
Electrical PCB baseline blob SHA: f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5

## 1. User-locked fabrication requirements

This board is intended for home toner transfer and chemical etching.

| Rule | Minimum | Preferred direction |
|---|---:|---|
| F.Cu track width | 1.00 mm | Wider, especially supply and return trunks |
| Track-to-track copper edge gap | 1.00 mm | Larger wherever routing space permits |
| Track-to-pad / pad-to-pad copper gap | 1.00 mm where fixed pad geometry allows | Never route through tight THT pad gaps |
| Copper layer | F.Cu only | No B.Cu, vias or jumpers without approval |

Design for imperfect toner transfer and lateral undercut. Do not rely on long etch times to clean narrow gaps: longer etching also attacks exposed trace edges and can reduce final track width. Avoid neck-downs, acute slivers, tiny isolated copper islands and long runs with marginal gaps. Use visible, inspectable clearances.

A test coupon should be included in the eventual fabrication package. It should contain 1.00 mm tracks and 1.00 mm gaps, plus wider variants and representative THT pad escapes. This validates the actual printer, paper, transfer, copper and etchant process before the full board is committed.

## 2. Card-edge vertical keep-out

The CAB cards are vertical and enter the 805 connectors along the front-to-back direction. The card PCB edge travels through a vertical plane above MAINBOARD.

Mandatory limit:
- No MAINBOARD component may exceed 16.0 mm height above the MAINBOARD surface where its physical envelope intersects a CAB-card edge/insertion plane.
- Check component bodies, leads, solder tails, connector housings, mating plugs and assembly tolerances, not just footprint origins.
- This is a local keep-out along each card path, not a blanket 16 mm limit across the entire MAINBOARD.
- Low-profile components at or below 16.0 mm may remain if their complete physical envelope clears the card and insertion/removal sweep.
- Do not move a component solely because its 2D footprint overlaps a card plane.

Current working slot geometry:
- Slot center planes X = 24.0, 50.6, 77.2 and 103.8 mm.
- Slot pitch = 26.6 mm.
- Card depth envelope used in the existing study: Y = 37…237 mm.
- Connector usable insertion height is still a working assumption and must be checked against the delivered 805 connector before mechanical release.

Known high-profile conflicts from the vertical clearance recheck:
- C5 and C6: SR Passives MPEM-4U7R20/100, nominal body height 19.6 mm.
- These are above the 16 mm limit and require relocation or a separately approved mechanical change.
- The previous trial locations/rotations are not accepted as a PCB solution until all four affected nets are rerouted and verified.
- Existing report identifies the other currently known MAINBOARD components as below the 16 mm threshold; confirm exact selected parts and socket heights during final 3D assembly review.

## 2A. C5/C6 low-profile placement candidate

The preferred first placement trial is the lying-flat arrangement documented in `C5_C6_LOW_PROFILE_LYING_FLAT_RECHECK_R0.2_2026-12-08.md`: C5 at (35.6,64.0), C6 at (35.6,92.0), both 90°, with nominal body height 11.5 mm. This remains a mechanical candidate only. It has 1.0 mm bare-board clearance to the Slot 1 facing surface and 4.4 mm to Slot 2; CAB-card component/lead envelopes still need checking. All four affected nets remain to be rerouted under the 1.00/1.00 mm copper rules. Underside mounting is a separate, unassessed option pending enclosure-floor and solder-tail clearance.

## 3. Electrical architecture that must remain intact

- There is one physical external 1P8T selector.
- MAINBOARD has two physically separate four-signal sockets feeding that one selector.
- Socket group A: SLOT1_SIM_A_OUT, SLOT1_SIM_B_OUT, SLOT2_SIM_A_OUT, SLOT2_SIM_B_OUT.
- Socket group B: SLOT3_SIM_A_OUT, SLOT3_SIM_B_OUT, SLOT4_SIM_A_OUT, SLOT4_SIM_B_OUT.
- All eight output nets remain independent until the external selector.
- CAB_SELECTED is the separate common-return signal from the selector to MAINBOARD 2, as documented in the project architecture.
- PWR_0V and AGND remain separate nets.
- The current real connector candidate is Amphenol FCI 75869-130LF (2×2, 2.54 mm pitch, THT) with mating receptacle 71600-104LF. It is not yet approved or placed in the PCB; its mated plug/cable envelope and strain relief still need review. The earlier 3.96 mm / 2.20 mm geometry is only a provisional alternate study.

## 4. Why the current R0.4 PCB cannot simply be widened

Static audit of the source PCB:
- 763 F.Cu track segments.
- 755 segments are 0.20 mm wide.
- 7 segments are 0.45 mm wide.
- 1 segment is 0.15 mm wide.
- Existing routing length is approximately 3,750.1 mm.
- The source board is therefore not compatible with the new 1.00/1.00 mm rules.

A global width edit would cause collisions and does not create missing routing space. The design needs a new single-sided routing plan, not an automatic track-width inflation. Keep the R0.4 source untouched as the rollback/electrical baseline.

## 5. Required redesign order

1. Lock exact THT connector footprints and mating-plug body envelopes for the two four-signal sockets.
2. Reserve four card-edge height keep-out corridors on MAINBOARD using the actual card thickness, insertion position and 805 connector geometry.
3. Relocate only the known >16 mm components that intersect those corridors; C5/C6 are the current known candidates.
4. Rebuild the power distribution trunks (+12V, -12V, PWR_0V) with widths selected from verified current and voltage-drop requirements.
5. Route AGND separately from PWR_0V.
6. Route CAB_INPUT distribution.
7. Route all eight independent selector feeds to the two four-signal sockets, with lateral escapes from the 805 pads. Do not thread traces between adjacent 805 pads.
8. Complete all remaining signal nets on F.Cu only.
9. Run a static copper geometry audit: minimum track width, track-to-track edge clearance, pad clearances, no orphan segments, and no unintended shorts.
10. Run KiCad DRC using the 1.00 mm rules, inspect the 3D assembly and confirm the card-edge height corridors.
11. Produce a fabrication test coupon and printable copper artwork only after the above checks pass.

## 6. Current status — deliberately not a fabrication release

- The R0.4 PCB remains unchanged.
- No track was widened and no new route was added.
- No footprint was moved.
- No selector pin assignment or electrical net was changed.
- No KiCad DRC or 3D Viewer validation has been run.
- No fabricated board should be ordered or etched from R0.4.
- The next valid PCB deliverable must be a separate candidate file with a complete route that satisfies the user's 1.00 mm / 1.00 mm minimums and the 16 mm card-edge height limit.

This specification consolidates the latest fabrication and mechanical constraints. It is not itself a routed PCB or fabrication-ready output.
