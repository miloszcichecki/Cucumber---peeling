# RESTORE MASTER R4.27 — approved selector remap and first routed nets
Date: 2026-12-08
Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`

## Previous master
R4.26 commit: `743a86065b06507f540816a0a434e1d6c7dad512`

## Immutable source baseline
- `MAINBOARD_VARIANT_2_PAD_CANDIDATE_R0.2_2026-12-08.kicad_pcb`
- Blob SHA: `115b539b527b44b581537253bba720f32e80fbde`
- Remains unchanged: 38 footprints, 155 pads, 0 tracks, 0 vias, 0 zones.

## Current separate routing candidate
- `MAINBOARD_VARIANT_2_ROUTING_CANDIDATE_R0.1_2026-12-08.kicad_pcb`
- Latest verified blob SHA: `82beb426eab601b2f3f59d260e9bc34462548ec6`
- 38 footprints, 155 pads, 10 F.Cu segments, 0 vias, 0 zones.
- Candidate has partial routing only; not fabrication-ready.
- R1 moved to (23.08,40.00), rotation 180 degrees.
- Routed nets: INST_IN (4 segments) and INST_OUT (6 segments), each at 1.20 mm width.

## User-approved selector mapping
The user explicitly approved arbitrary connector pin ordering and the A/B swap within each adjacent J_SEL pin pair. Implemented in routing candidate:
- Pins 1/3/5/7 = Slot 1/2/3/4 SIM_B.
- Pins 2/4/6/8 = Slot 1/2/3/4 SIM_A.
- One physical 2x4 connector still feeds one physical external 1P8T selector.
Supporting files:
- `J_SEL_EXTERNAL_1P8T_SELECTOR_PINOUT_R0.4_2026-12-08.md`
- `MAINBOARD_PAD_NETLIST_R0.4_SELECTOR_REMAP.csv`
- `MAINBOARD_VARIANT_2_ROUTING_CANDIDATE_R0.1_REPORT.md`

## Static screening
- Candidate footprint/pad/net counts re-read after commit.
- Each of 10 segments checked against unrelated pads using circular pad-envelope approximation; no <1.00 mm copper-edge clearance violations reported.
- Cross-net track-to-track spacing checked; no <1.00 mm clearance violations reported.
- This is custom static screening only, not KiCad parser validation or DRC.
- No Gerber/plot inspection, zone refill, airwire/connectivity audit, 3D mechanical check, or physical etch test is claimed.

## Manufacturing rules retained
- F.Cu only; no B.Cu, vias or wire links without approval.
- 1.00 mm track width and copper-edge clearance are absolute minima; 1.20–1.50 mm preferred.
- No tracks between adjacent pads when their copper-edge gap is <1.00 mm.
- Preserve robust annular rings.
- PWR_0V and AGND remain separate.
- C5/C6 remain approved underboard direct-solder F.Cu lands.
- Preserve home-etch process coupon and manufacturing rules from R4.24.

## Next
Continue from the R0.1 routing candidate, never overwrite the R0.2 pad baseline. Route the remaining analog signal blocks first, then CAB_INPUT, selector feeds and broad power/ground distribution. Re-run static checks after each block and use KiCad DRC/plot review once KiCad tooling is available. Create the next Restore Master checkpoint after no more than 15 minutes of additional work.
