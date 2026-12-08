# MAINBOARD Variant 2 — routing candidate R0.2 report
Date: 2026-12-08
Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`

## Candidate
- File: `MAINBOARD_VARIANT_2_ROUTING_CANDIDATE_R0.2_2026-12-08.kicad_pcb`
- Blob SHA: `71fa335a5bc046d1b3d9305eb411365e09605947`
- Derived from R0.1 blob `82beb426eab601b2f3f59d260e9bc34462548ec6`; R0.1 remains unchanged.
- 38 footprints, 155 pads, 20 F.Cu segments, 0 vias, 0 zones.
- All newly added tracks are 1.20 mm wide.

## Newly routed blocks
- `MODE_SELECTED`: 4 segments, J_MODE.2 to U7.5.
- `LINE_OUT`: 6 segments, J_MODE.3 to U7.12 and U7.13. U7.12/U7.13 are tied on the same net by an outside route around the right side of the U7 pad row; no track is squeezed between adjacent DIP pads.
- Existing `INST_IN` and `INST_OUT` routes from R0.1 are retained.

## Static geometry screening
- Re-read all 38 footprints and 155 pads from the candidate source.
- Checked all 10 newly added segments against unrelated pads using a conservative circular pad-envelope approximation; no copper-edge clearance below 1.00 mm was found.
- Checked the new segments against all pre-existing segments and one another across different nets; no copper-edge clearance below 1.00 mm was found.
- Track width for all added segments: 1.20 mm.
- New routing is F.Cu only; no vias, B.Cu, jumpers or copper zones were added.
- This is a custom static geometry check, not KiCad parser validation or DRC.

## Not yet routed
- LINE_HOT_PAD / LINE_COLD_PAD and the remaining pad-selection resistor network.
- CAB_INPUT distribution.
- Eight independent selector output feeds.
- +12V, -12V and PWR_0V distribution; AGND remains a separate net.
- Remaining analog line-conditioning interconnects.

## Fabrication status and limits
This remains a **partial routing candidate, not fabrication-ready**. KiCad CLI/pcbnew parser and DRC, zone refill, connectivity/airwire validation, Gerber/plot review, 3D mechanical verification and physical toner-transfer testing have not been performed. Static pad envelopes do not fully model rectangular pad corners, solder-mask expansion, component bodies, drill tolerances or toner-transfer defects.

## Manufacturing rules retained
- F.Cu only; no B.Cu, vias or wire links without approval.
- 1.00 mm track width and copper-edge clearance are absolute minima; 1.20–1.50 mm preferred.
- No routing between adjacent pads whose copper-edge gap is below 1.00 mm.
- Preserve robust THT annular rings.
- Keep PWR_0V and AGND separate.
- C5/C6 retain approved underside direct-solder F.Cu lands.
