# MAINBOARD Variant 2 — routing candidate R0.1 report
Date: 2026-12-08
Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`

## Candidate file
`MAINBOARD_VARIANT_2_ROUTING_CANDIDATE_R0.1_2026-12-08.kicad_pcb`

Latest verified blob SHA: `82beb426eab601b2f3f59d260e9bc34462548ec6`
Candidate was derived from the immutable pad candidate R0.2 (blob `115b539b527b44b581537253bba720f32e80fbde`).

## Implemented changes
1. Applied the user's approval to swap A/B signal assignment within each J_SEL adjacent pin pair.
   - Odd pins 1/3/5/7: SLOT1/2/3/4_SIM_B_OUT.
   - Even pins 2/4/6/8: SLOT1/2/3/4_SIM_A_OUT.
   - One physical 2x4 connector and one external 1P8T selector are retained.
2. Repositioned R1 to origin (23.08,40.00), rotation 180 degrees.
   - R1.1 INST_IN is now at (23.08,40.00).
   - R1.2 AGND is now at (12.92,40.00).
3. Added a first partial F.Cu route set:
   - INST_IN: 4 segments, 1.20 mm width, from J_INST_IN.1 through R1.1 to U6.3.
   - INST_OUT: 6 segments, 1.20 mm width, tying U6.2 and U6.6 to J_MODE.1. The route goes around the U6 pad field rather than squeezing between adjacent DIP pads.

## Static geometry screening performed
- 38 footprints, 155 pads.
- 10 F.Cu segments, all 1.20 mm wide.
- 0 vias, 0 zones.
- The script checked each routed segment against unrelated footprint pads using a conservative circular pad-envelope approximation and a 1.00 mm minimum copper-edge clearance threshold. No violations were reported.
- Cross-net track-to-track spacing was checked between the 10 segments. No violations were reported.
- J_SEL pad-net assignments were re-read from the committed candidate and verified against the approved table in `J_SEL_EXTERNAL_1P8T_SELECTOR_PINOUT_R0.4_2026-12-08.md`.

## Important limitations
This is a **partial routing candidate**, not a completed or fabrication-ready MAINBOARD.
- Most nets remain unrouted.
- No KiCad CLI/pcbnew parser or DRC was available during this work.
- No KiCad zone refill, connectivity/airwire validation, Gerber/plot review, 3D mechanical check, or physical etch test is claimed.
- The static clearance script does not replace KiCad DRC and does not fully model rectangular pad corners, solder-mask expansion, component body clearance, drill tolerances, or real toner-transfer edge defects.
- No claims are made about the unresolved +12V, -12V, PWR_0V, AGND, CAB_INPUT, LINE_* distribution routes or the remaining selector feeds.

## Manufacturing constraints retained
- F.Cu only.
- No B.Cu, vias or wire links without approval.
- 1.00 mm track width and 1.00 mm copper-edge clearance are absolute minima; 1.20–1.50 mm preferred where routing allows.
- No routing between adjacent pads whose copper-edge gap is below 1.00 mm.
- Preserve robust THT annular rings.
- PWR_0V and AGND remain separate.
- C5/C6 retain the approved underboard direct-solder F.Cu lands.

## Next routing order
1. Finish local analog signal blocks: MODE_SELECTED, LINE_OUT and pad-selection network.
2. Plan CAB_INPUT distribution and eight independent selector feeds using the approved J_SEL pinout.
3. Plan power distribution as broad trunks/branches; keep PWR_0V and AGND separate.
4. Re-run full geometry checks after each block, then KiCad DRC and plot review when KiCad tooling is available.
