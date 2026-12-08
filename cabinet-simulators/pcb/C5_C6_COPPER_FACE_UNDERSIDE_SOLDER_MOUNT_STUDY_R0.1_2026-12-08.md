# C5/C6 COPPER-FACE UNDERSIDE SOLDER-MOUNT STUDY R0.1 — 2026-12-08

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
MAINBOARD electrical baseline: `MAINBOARD_4SLOT_MOUNTING_CANDIDATE_R0.4.kicad_pcb`
Baseline blob SHA: `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`

## 1. User clarification — mounting method

The user clarified that C5/C6 may be mounted lying flat underneath MAINBOARD, with their leads bent and soldered directly onto copper tracks/lands. The intended construction is:
- no B.Cu copper;
- no plated through-hole capacitor pads;
- no component leads threaded through plated PCB holes;
- no drilled mounting holes for the capacitor leads;
- both electrical connections are made by soldering the bent capacitor leads directly onto F.Cu surface copper lands/tracks.

This is a non-standard, hand-assembled mounting method. It must be treated as a deliberate assembly detail, not as ordinary THT placement.

## 2. New KiCad footprint

Added:
`cabinet-simulators/pcb/footprints/CabinetSim_Custom.pretty/C_MPEM_4U7R20_100_UNDERBOARD_SOLDER_LANDS.kicad_mod`

Footprint properties:
- SMD-style copper lands on F.Cu only.
- No drill definitions and no through-hole pads.
- Two rectangular solder lands, each 2.4 × 3.0 mm.
- Land center pitch: 20.0 mm.
- Pad 1 at (0,-10.0); pad 2 at (0,+10.0).
- Body outline model: 19.6 × 22.0 mm in this orientation, corresponding to the lying-flat capacitor envelope used in the earlier mechanical study.
- Courtyard outline: 20.6 × 23.0 mm.
- Footprint is intended for the two capacitor leads to be bent flat and soldered to the lands. It does not contain a B.Cu element or any drilled lead hole.

The footprint is a reusable library item only. It has not yet been placed in a MAINBOARD Variant 2 PCB.

## 3. Provisional placement coordinates

The previous lying-flat XY candidate is retained for evaluation, now expressed in the custom footprint's native orientation (0°):
- C5 center: (35.6,64.0) mm.
  - Pad 1 / LINE_HOT: (35.6,54.0) mm.
  - Pad 2 / LINE_HOT_AC: (35.6,74.0) mm.
- C6 center: (35.6,92.0) mm.
  - Pad 1 / LINE_COLD: (35.6,82.0) mm.
  - Pad 2 / LINE_COLD_AC: (35.6,102.0) mm.

Nominal body XY envelope for each capacitor:
- X=25.8…45.4 mm.
- C5 Y=53…75 mm.
- C6 Y=81…103 mm.

The Slot 1 bare card-face datum at X=24.8 mm leaves only 1.0 mm nominal clearance to the capacitor body envelope. This remains tight and is not accepted as a final mechanical clearance until the CAB-card facing-side component/lead envelope and insertion sweep are checked.

## 4. Electrical routing status — not yet routed

The four affected nets remain:
- C5 pad 1: LINE_HOT (net 12).
- C5 pad 2: LINE_HOT_AC (net 13).
- C6 pad 1: LINE_COLD (net 7).
- C6 pad 2: LINE_COLD_AC (net 8).

The original R0.4 board routes these nets using 0.20 mm tracks and the original capacitor THT pad positions. Those tracks cannot be reused as compliant Variant 2 routing and do not connect to the new surface lands.

The new footprint therefore must not be mistaken for a completed electrical PCB modification. The four nets still need new F.Cu routing at minimum 1.00 mm track width and 1.00 mm track-to-track edge clearance, with all other pad clearances checked. The routes must connect the line-input source and downstream conditioning network while preserving net identity and the matched hot/cold topology.

Do not simply widen the old traces. Do not retain orphaned old track segments when the actual Variant 2 reroute is made.

## 5. Assembly and reliability checks still required

Before accepting this mounting method:
- confirm actual lead diameter and lead bend radius from the delivered MPEM capacitors;
- ensure each lead rests fully on its copper land without tension;
- provide a suitable mechanical restraint/adhesive for the capacitor body so vibration and cable handling do not load the solder joints;
- preserve creepage/clearance appropriate to the line-input coupling circuit and 100 V capacitor rating;
- check that the body and bent leads do not touch unrelated F.Cu copper or exposed pads;
- inspect the soldering iron access and ensure the body material tolerates the soldering process;
- check the underside Z-envelope to the chassis, wiring and mounting hardware.

Because the leads are directly soldered to surface lands, solder-mask openings and copper-land dimensions must be reviewed in the actual board context. The standalone footprint alone does not prove a robust solder joint or mechanical assembly.

## 6. Status

- User's copper-face direct-solder mounting method is recorded.
- A no-drill F.Cu-only footprint library item has been added.
- The footprint is not yet placed on a PCB.
- No new C5/C6 electrical route is claimed.
- MAINBOARD R0.4 remains untouched as Variant 1.
- Variant 2 remains in development and is not a fabrication release.
