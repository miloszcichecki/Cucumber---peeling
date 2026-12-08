# MAINBOARD vertical card-clearance recheck R0.2
Date: 2026-12-08
Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Source PCB: `cabinet-simulators/pcb/MAINBOARD_4SLOT_MOUNTING_CANDIDATE_R0.4.kicad_pcb`
Source SHA: `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`

## 1. Corrected mechanical criterion

This recheck supersedes the earlier conservative assumption that every footprint intersecting the card's XY plane must be moved.

Working Z stack, per user:
- 805 connector height / usable insertion datum assumed: 16.0 mm.
- Existing tongue overtravel: +2.0 mm.
- Card lower edge is therefore treated as Z = 18.0 mm above MAINBOARD.
- A component up to 16.0 mm high has nominally 2.0 mm vertical clearance and may remain.
- Components taller than 16.0 mm must be checked for intersection with the card plane.
- The desired additional 1 mm clearance above the component is retained as a design target where possible.

The card occupies a vertical plane at each slot X coordinate, but the relevant collision volume starts at Z=18 mm. Low-profile parts below that height do not collide merely because their footprint crosses the card's XY projection.

## 2. Components that actually require attention

| Ref | Part | Known/nominal height | Result |
|---|---|---:|---|
| C5 | SR Passives MPEM-4U7R20/100 film capacitor | 19.6 mm | **Relocate** — 3.6 mm taller than the 16 mm safe-height threshold; current body crosses J_SLOT1 card plane |
| C6 | SR Passives MPEM-4U7R20/100 film capacitor | 19.6 mm | **Relocate** — 3.6 mm taller than the 16 mm safe-height threshold; current body crosses J_SLOT1 card plane |

With the card lower edge at 18 mm, C5/C6 would geometrically overlap the card by about 1.6 mm. For a 1 mm air gap, the card would need to rise to 20.6 mm, which would add 2.6 mm to the card/tongue stack. Relocating these two capacitors is preferable to consuming that vertical allowance.

## 3. Parts that should remain in place

The following previous audit items are not, on current known package dimensions, reasons for relocation under the corrected Z-clearance rule:

- R4/R5, R1/R2/R3/R8: DIN0207 axial resistors, nominal body diameter about 2.5 mm.
- C7/C8 and C1/C2: small disc capacitors, nominal body thickness/diameter around 1.6–3 mm.
- JP_PAD: 2×3 header placeholder; expected height below 16 mm, but exact fitted header body should be checked when selected.
- U6/U7: DIP-8 / DIP-14 packages; package body height expected well below 16 mm, excluding any unusually tall socket.
- The other low-profile connectors/testpoints should not be moved solely because their footprint outline crosses a card-plane projection.

These parts may still need ordinary PCB-to-PCB placement clearance or soldering access, but that is a different check from the card's elevated vertical collision envelope. Do not move them merely to make the XY projection empty.

## 4. Trial relocation for C5/C6 only

The prior placement study's narrow-axis rotation remains the least disruptive candidate:

| Ref | Existing centre | Trial centre | Rotation |
|---|---:|---:|---:|
| C5 | (30.0, 68.0) | (35.5, 63.0) | 90° |
| C6 | (30.0, 89.0) | (35.5, 91.0) | 90° |

For the 22 × 11.5 mm body, this gives an approximate XY body envelope:
- C5: X=29.75…41.25, Y=52…74 mm.
- C6: X=29.75…41.25, Y=80…102 mm.

These envelopes clear all four card slot planes (X=24.0, 50.6, 77.2, 103.8 mm) with useful lateral margin and do not require moving R4/R5/JP_PAD/C7 or the other low-profile parts based on card Z clearance.

## 5. Electrical-routing feasibility warning

The above C5/C6 positions are placement trials, not yet a safe routed PCB revision.

Rotating and moving C5/C6 changes all four pad coordinates. The existing single-sided F.Cu tracks cannot simply be left attached to the old pad locations. A preliminary straight-line connection check found that direct routes from the proposed pads to the existing net stubs would cross existing vertical power tracks (including -12V and PWR_0V rails). The affected nets are:
- C5 pad 1: LINE_HOT
- C5 pad 2: LINE_HOT_AC
- C6 pad 1: LINE_COLD
- C6 pad 2: LINE_COLD_AC

These four connections must be rerouted around the existing power rails with valid same-layer clearances, or the capacitor placement must be revised. No tracks have been deleted, moved or replaced in this recheck. Do not fabricate the placement trial as-is.

## 6. Status

- Corrected Z-based component classification: complete.
- Only mandatory high-profile relocation candidates identified: C5 and C6.
- R4/R5/JP_PAD/C7/R1/U6/R2/R3/R8/C8: retain current positions for this card-height criterion.
- Trial C5/C6 coordinates: identified, not committed to PCB.
- Electrical rerouting: pending.
- KiCad DRC / 3D collision test / physical fit: not run.
- R0.4 remains unchanged rollback source.
