# RESTORE MASTER R4.28 — MODE_SELECTED and LINE_OUT routed
Date: 2026-12-08
Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`

## Previous restore master
- R4.27 commit: `9b426412246172a8b389281b244d61a6791b019c`

## Immutable baseline
- `MAINBOARD_VARIANT_2_PAD_CANDIDATE_R0.2_2026-12-08.kicad_pcb`
- Blob SHA: `115b539b527b44b581537253bba720f32e80fbde`
- Preserve unchanged: 38 footprints, 155 pads, 0 tracks, 0 vias, 0 zones.

## Current separate routing candidate
- `cabinet-simulators/pcb/MAINBOARD_VARIANT_2_ROUTING_CANDIDATE_R0.2_2026-12-08.kicad_pcb`
- Blob SHA: `71fa335a5bc046d1b3d9305eb411365e09605947`
- Derived from R0.1 blob `82beb426eab601b2f3f59d260e9bc34462548ec6`; R0.1 remains unchanged.
- 38 footprints, 155 pads, 20 F.Cu segments, 0 vias, 0 zones.
- Added routes: MODE_SELECTED (4 segments) and LINE_OUT (6 segments), all 1.20 mm.
- Existing INST_IN and INST_OUT routes retained.
- PCB file commit: `81886ae5b0b92ca49032eaf8103104a60c96810d`
- R0.2 report commit: `e2850345639302479fc8bc7ec5f87261d45fbbd2`

## Static screening
- Ten new segments checked against unrelated pads using conservative circular pad envelopes; no <1.00 mm clearance violations found.
- Ten new segments checked against existing tracks and each other across different nets; no <1.00 mm clearance violations found.
- Static screening is not KiCad parser validation or DRC.
- No KiCad zone refill, airwire/connectivity audit, Gerber/plot review, 3D mechanical check or physical etch test is claimed.

## User-approved electrical and fabrication constraints retained
- One 2x4 connector J_SEL feeding one physical external 1P8T selector.
- J_SEL odd pins 1/3/5/7 = Slot1/2/3/4 SIM_B; even pins 2/4/6/8 = Slot1/2/3/4 SIM_A.
- F.Cu only; no B.Cu, vias or wire links without approval.
- 1.00 mm track width and copper-edge clearance are absolute minima; 1.20–1.50 mm preferred.
- Do not route between adjacent pads when their copper-edge gap is below 1.00 mm.
- Preserve robust annular rings and conservative toner-transfer geometry.
- PWR_0V and AGND remain separate.
- C5/C6 remain approved underboard direct-solder F.Cu lands.

## Next routing
Continue with the pad-selection network (LINE_HOT_PAD, LINE_COLD_PAD, PRO/CONS branches), then CAB_INPUT, eight independent selector feeds and broad power distribution. Keep the candidate separate from the immutable pad baseline and re-run static geometry checks after each block.
