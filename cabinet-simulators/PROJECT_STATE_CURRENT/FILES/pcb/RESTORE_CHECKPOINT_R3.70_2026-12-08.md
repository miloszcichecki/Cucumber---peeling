# RESTORE CHECKPOINT R3.70 — 2026-12-08

## Repository
- Repository: `miloszcichecki/Cucumber---peeling`
- Branch: `cab-fender-twin-bassman`
- MAINBOARD route experiment commit: `9c2e0b33e32e770790415006c78bdf210776b533`
- Reverted experiment commit: `41488d2e5ddcc08e6654498923b1064b33c30a09`
- Test workflow: #47944019235
- Rollback workflow: #47944237669 (queued at checkpoint creation)

## What was tested
Added 16 direct straight F.Cu links from J_SLOT1..4 signal pads to J_SEL pins 2..9 and 11..18, using the explicit net map in MAINBOARD_SLOT_ESCAPE_PLAN_R0.1.md.

The KiCad 9.0.9 workflow completed successfully, but the DRC result rejected this route:
- MAINBOARD DRC violations increased to 43, primarily tracks_crossing and pad/track conflicts.
- Unconnected pairs fell from 36 to 20, which is not an acceptable trade because the copper crossings are invalid.
- The 16-link experiment was removed from route_mainboard_known_nets.py. Do not reapply the direct-link block.

## Current accepted route baseline
The restored MAINBOARD route script is the prior partial-routing baseline:
- 83 F.Cu track segments, 0 vias.
- The earlier 36 unconnected-pad pairs are expected to return after rollback workflow #47944237669 completes.
- Earlier baseline DRC had 0 geometric violations; verify this with the rollback workflow before relying on it.

## Engineering conclusion / next method
The selector signal fanout cannot be implemented as 16 straight-line F.Cu links through the current existing copper and connector geometry.
Continue with one of:
1. Re-layout the selector harness footprint and/or slot connector geometry to create non-crossing ordered signal corridors, while preserving the approved electrical selector mapping; or
2. Use explicit insulated THT wire links for proven crossovers. Each link must have real anchor pads, a net name, span, assembly instruction and BOM entry. Never represent an insulated wire as a PCB copper track.

Before choosing, map all crossings and determine the minimum number of physical jumpers or footprint/layout changes. Keep the 0-geometric-violation baseline. No DRC suppression.

## CAB-FENDER mechanical blocker
The current generator still outputs 58 x 175 mm, while the controlling placement/ground plan specifies a 120 x 58 mm card envelope and explicitly rejects the 160 x 78 / tall-card candidate. This placement must be re-packed and mechanically corrected before routing or fabrication. Do not treat the current CAB-FENDER candidate as mechanically valid.

## Release status
Neither board is ready for fabrication. No Gerbers, drills or BOM/position release should be issued from these provisional candidates.
