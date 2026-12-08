# RESTORE MASTER R4.30 — top-side laydown C5/C6 candidate

Date: 2026-12-08  
Repository: `miloszcichecki/Cucumber---peeling`  
Branch: `cab-fender-twin-bassman`

## Previous immutable partial-routing baseline
- R0.2 PCB: `MAINBOARD_VARIANT_2_ROUTING_CANDIDATE_R0.2_2026-12-08.kicad_pcb`
- Blob SHA: `71fa335a5bc046d1b3d9305eb411365e09605947`
- 38 footprints, 155 pads, 20 F.Cu segments, 0 vias, 0 zones.

## New C5/C6 top-side candidate
- PCB: `MAINBOARD_VARIANT_2_TOPSIDE_CAP_CANDIDATE_R0.3_2026-12-08.kicad_pcb`
- Blob SHA: `9983284ebdcfcbdf30cfb34b6891d6157768b923`
- Source commit: `55262fda771d45b14573fde6a881c19a9d04a369`
- C5/C6 changed from no-drill underside direct-solder lands to THT pads for top-side laydown mounting.
- 2.2 mm pad diameter, 1.0 mm drill, 20 mm pitch; F.Cu/F.Mask only.
- Body envelope 19.6 × 22 mm; nominal height above PCB 11.5 mm.
- Candidate placement: C5 (35.6,64.0), C6 (35.6,92.0) mm.

## Governing user decisions
- Top-side laydown installation is the first-choice C5/C6 arrangement.
- Underside installation is considered only if top-side placement cannot be made to fit; then verify the complete physical stack and actual card insertion/extraction sweep. No arbitrary 1 mm underside clearance rule.
- Wire links are a last resort after placement/routing alternatives are exhausted. Six is an emergency ceiling, not a target. Aim for zero.
- Keep one physical external 1P8T selector and one 2×4 selector connector; preserve approved pin mapping.
- F.Cu only; no B.Cu, vias or hidden copper layer. PWR_0V and AGND remain separate.
- Tracks >=1.00 mm, prefer 1.20–1.50 mm or wider; copper-edge clearance >=1.00 mm wherever practical.

## Current routing state and release limits
- 20 F.Cu segments retained from R0.2: INST_IN, INST_OUT, MODE_SELECTED and LINE_OUT.
- Pad-selection network, CAB_INPUT distribution, eight selector output feeds, power distribution and remaining analog connections are not routed.
- No wire links are implemented.
- Candidate report: `MAINBOARD_VARIANT_2_TOPSIDE_CAP_CANDIDATE_R0.3_REPORT.md`.
- Policy: `MAINBOARD_CAPACITOR_AND_WIRE_LINK_POLICY_R0.2_2026-12-08.md`.
- No KiCad parser/DRC, airwire/connectivity, Gerber, 3D assembly or physical etch validation is claimed. This checkpoint is not a fabrication release.
