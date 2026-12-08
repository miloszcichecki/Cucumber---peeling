# MAINBOARD card-bank geometry R0.4 — corrected 50 × 200 mm speaker cards

Date: 2026-12-08
Branch: `cab-fender-twin-bassman`
Status: binding card dimensions; connector datum and final two-face placement remain to be verified.

## Coordinate convention

- Chassis X: across rack width.
- Chassis Y: front-to-back.
- Chassis Z: vertical, from chassis floor toward top cover.
- MAINBOARD remains the horizontal backplane in the chassis.
- Each speaker card has a **50.0 mm vertical dimension** and a **200.0 mm front-to-back dimension**.
- Card PCB thickness: 1.6 mm nominal.

## Card outline

The active card envelope is 50.0 mm (vertical) × 200.0 mm (front-to-back). This replaces every previous daughtercard outline. The 200 mm axis follows chassis Y; the 50 mm axis follows chassis Z.

Do not infer the mating edge or edge-finger arrangement from the obsolete R07 board file. The 805 connector's exact mating datum, card insertion edge and orientation must be reconstructed from the corrected card design and the actual connector sample/drawing.

## MAINBOARD slot references

The existing MAINBOARD candidate currently places the four socket centres at:

| Slot | X | Y |
|---|---:|---:|
| J_SLOT1 | 24.0 mm | 137.0 mm |
| J_SLOT2 | 50.6 mm | 137.0 mm |
| J_SLOT3 | 77.2 mm | 137.0 mm |
| J_SLOT4 | 103.8 mm | 137.0 mm |

- Centreline pitch: 26.6 mm.
- First-to-fourth centreline span: 79.8 mm.
- MAINBOARD outline candidate: 140 × 170 mm; this is independent of the card envelope.

These are preserved PCB references, not proof that the existing socket placement or card insertion path is mechanically correct for the revised card.

## Mandatory next mechanical checks

1. Rebuild the CAB speaker card outline to exactly 50 × 200 mm.
2. Place all components on both faces within that outline.
3. Identify the actual 805 card-mating edge, contact orientation, insertion depth and seating datum using the delivered connector or a controlled drawing.
4. Derive each card's complete swept volume, including PCB thickness, component bodies, leads, solder, socket housing, movement and tolerances.
5. Recheck MAINBOARD component heights and lateral clearances against that true swept volume.
6. Recheck the rack depth and 2U vertical stack using the corrected card and measured connector.

## Height rule on MAINBOARD

The 14.0 mm MAINBOARD assembly-height target remains local to the actual card insertion corridor only. It is not a global board height limit. The corridor must be derived from the corrected card/connector assembly. Taller parts outside it must clear the full component envelopes on both card faces.

## Release status

- Corrected card dimensions: binding.
- Final corrected CAB PCB outline and two-face placement: pending.
- Actual connector/mating datum: pending.
- MAINBOARD swept-volume audit: pending.
- 2U fit: provisional, not approved.
- No DRC, full 3D assembly pass or physical fit is claimed.
