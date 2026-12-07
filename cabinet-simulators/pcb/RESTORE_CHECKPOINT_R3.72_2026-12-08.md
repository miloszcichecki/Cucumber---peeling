# RESTORE CHECKPOINT R3.72 — 2026-12-08

## Repository
- Repository: `miloszcichecki/Cucumber---peeling`
- Branch: `cab-fender-twin-bassman`

## User-confirmed mechanical architecture
- All plug-in daughtercards share one common edge-contact start datum relative to the card's front-facing end.
- All daughtercard edge sockets on MAINBOARD must lie on one common straight connector line, with common orientation and mating datum.
- Applies to CAB-FENDER/speaker-response, microphone, microphone-selector, output/interface, power-interface and future plug-in cards.
- All cards must remain behind the front-panel inner plane when fully seated, with positive tolerance clearance.
- One continuous removable top retaining flat/bar spans the card bank. It prevents upward withdrawal but is not tightened as a clamp and must not bend PCBs or point-load the laminate.
- Cards insert downward from above and extract upward; front panel remains installed; cards are not hot-swappable.
- CAB-FENDER remains 58 × 175 mm. Its card-edge start must use the common datum.

## New/updated documents
- Added `COMMON_DAUGHTERCARD_EDGE_DATUM_AND_RETENTION_STANDARD_R0.1.md` (commit `d7b84de7a50f93c3c2c4c6c035d855b1d534630a`).
- Updated CAB-FENDER placement/ground plan to remove the stale 120 × 58 mm mechanical-authority line and conform to the shared datum (commit `b70598c5a316aa68b447816d74d103677e2dede5`).
- Updated MAINBOARD design with common socket-line and continuous retainer requirements (commit `548129591bec41b462f8a5aed5d1420be42869c0`).

## Critical MAINBOARD geometry finding
The current four-slot placement report has socket centres:
- J_SLOT1: (50,18) mm
- J_SLOT2: (50,50) mm
- J_SLOT3: (50,82) mm
- J_SLOT4: (50,114) mm

These four sockets are not collinear on one common connector line in the current placement. Therefore, the current MAINBOARD placement is not compliant with the newly confirmed shared card-bank architecture and must be reorganized before adding more slot-to-selector copper. Do not treat the current four-socket arrangement as mechanically frozen.

## Electrical routing baseline and release boundary
- The rollback workflow after the rejected direct 16-track selector fanout completed successfully (run 47944237669, commit 41488d2e5ddcc08e6654498923b1064b33c30a09).
- Subsequent generator build workflow completed successfully (run 47944237669 / generated placement commit 20ead32); MAINBOARD report shows 67 F.Cu segments, zero vias, and zero geometric DRC violations, but 36 unconnected pad pairs remain.
- The previous direct 16-track fanout was rejected because it generated 43 geometric violations. Do not repeat that routing.
- CAB-FENDER placement report shows 112/112 references placed, 75 F.Cu tracks and zero vias; it is still not routed. Current DRC shows 8 edge-clearance violations at the placeholder J1 edge pads and 174 unconnected pad pairs.
- No board is fabrication-ready. Exact edge connector mating geometry and mechanical stack-up remain open.

## Next engineering sequence
1. Reorganize MAINBOARD so every daughtercard socket is on one common straight connector line, with equal insertion datum and enough card spacing for the continuous retaining bar.
2. Update the slot/selector electrical mapping and placement report to match the new physical order without electrically joining independent card signals.
3. Re-route the MAINBOARD from the corrected geometry in controlled batches, retaining F.Cu-only/no-via design and documenting actual insulated THT wire links.
4. Route CAB-FENDER with its two independent Twin/Bassman paths preserved; fix J1 placeholder edge DRC only after the actual connector drawing and edge-contact geometry are verified.
5. Produce the coordinated 1:1 mechanical assembly drawing and final release checks before fabrication.
6. Keep microphone PCB design work on hold until MAINBOARD and CAB-FENDER are completed, while ensuring the microphone card follows this shared mechanical datum.

## Explicit non-claims
This checkpoint does not claim that the current MAINBOARD geometry is mechanically compliant, that selector routing is complete, or that either PCB is fabrication-ready.
