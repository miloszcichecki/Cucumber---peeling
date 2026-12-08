# RESTORE POINT R3.29 — Bassman two-part-open rear evidence

Date: 2026-12-07
Branch: cab-fender-twin-bassman
Previous restore point: RESTORE_POINT_R3.28_2026-12-07.md
Previous restore commit: 71c9c0673604e09d7c1a59c1aace54b1338e9efe
Engineering report commit: 0af582e0f648955a7bd39da8cbbc566bcd2c5757

## Completed
- Added BASSMAN_5F6A_REAR_PANEL_EVIDENCE_UPDATE_R0.2.md.
- Added specialist 5F6A reproduction-cabinet evidence identifying a two-part-open rear wall and floating 4×10 baffle.
- Reclassified the Bassman enclosure candidate as partially open / two-part open, not sealed and not bass reflex.
- Recalculated the gross internal rectangular envelope from 59.7 × 57.5 × 26.7 cm external dimensions and illustrative 19.05 mm shell: approximately 68.7 L before baffle, drivers, chassis and bracing.
- Confirmed the old 75.4 L vented model remains physically invalid and withdrawn from the physical Bassman target.
- Preserved all earlier reports and source netlists unchanged.

## Current status
- Twin: existing low-frequency model and driver-array work preserved; complete full-band circuit, component tolerance acceptance, op-amp/device validation, BOM, schematic and PCB remain outstanding.
- Bassman: rear construction class provisionally identified as two-part open; exact aperture geometry, net volume and physical LF target remain OPEN.
- The Bassman R0.4 low-frequency SPICE block still represents the withdrawn vented experiment and is NOT releasable.
- No microphone, room, ambience, reverb, extra cabinet families, selector or buffer added.
- Shared supply remains ±12 V / 0 V; THT passives remain preferred.
- No final PCB/BOM freeze.

## Next restore instruction
Continue from this state. Do not revive the 75.4 L vented model as the physical 5F6-A reference. Parameterize the Bassman open-back LF response using measured/reliable two-part rear-panel dimensions; continue Twin full-band component-level implementation and validation independently. Procurement must prioritize small-quantity suppliers in Poland.
