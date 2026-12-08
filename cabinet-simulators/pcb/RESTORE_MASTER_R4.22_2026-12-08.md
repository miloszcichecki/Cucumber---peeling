# RESTORE MASTER R4.22 — 2026-12-08 — pad geometry revision proposal

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Parent checkpoint: `5b569612ed00691aa823371b27e627832c4c4029`
Proposal commit: `584d250b1b0dab8120f603769a0b82f4f953fc2b`

## New artifact
`cabinet-simulators/pcb/MAINBOARD_PAD_GEOMETRY_REVISION_PROPOSAL_R0.1_2026-12-08.md`

## User-approved direction
- DIP pads remain 1.60 mm; 0.94 mm nominal gap at 2.54 mm pitch is accepted as a pad-geometry exception.
- J_SLOT1…J_SLOT4: investigate oblong pads instead of 2.20 mm square lands. Final narrow dimension/drill must be based on actual Hongqiwei 805 contact dimensions and reliable annular ring.
- JP_PAD: investigate 1.60 mm pads. At 2.54 mm pitch this gives 0.94 mm nominal pad-edge gap. Verify hole against actual pin.
- J_SEL: current 2×4 candidate may be changed. First test 1.60 mm pads on 2.54 mm pitch with Ø1.02 mm drill if supported by the actual header pin; nominal gap 0.94 mm, nominal radial ring 0.29 mm. Compare alternatives only on grounded mechanical/electrical data.
- Preserve the connector hierarchy: one 2×4 first; two 4-pin if necessary; four 2-pin last resort.
- Continue to use one external physical 1P8T selector with eight independent feeds.

## Critical 805 caution
Current 805 footprint has 2.20 mm pads and Ø1.50 mm drill. Reducing the narrow pad axis to 1.60 mm while keeping Ø1.50 mm drill would leave only 0.05 mm nominal radial annular copper and is rejected. For Ø1.50 mm drill, a 2.10 mm narrow pad axis is needed to retain a 0.30 mm nominal ring. A narrower oval requires proof that the real connector pin accepts a smaller hole.

## Hard rules retained
- F.Cu only.
- Track width ≥1.00 mm absolute minimum.
- Copper-edge clearance ≥1.00 mm absolute minimum.
- No B.Cu, vias or jumpers without explicit approval.
- Keep PWR_0V separate from AGND.
- C5/C6 remain underside direct-solder lands, no drill, F.Cu only.
- DIP pad-to-pad exception accepted; no routing between adjacent DIP pads.
- No routing between any adjacent pad pair with <1.00 mm gap.

## Board/validation status
- Variant 2 remains unchanged: 38 footprints, 155 pads, 0 tracks, 0 vias, 0 copper zones.
- No PCB footprint has been edited in R4.22.
- Exact Hongqiwei 805 pin dimensions and recommended hole still need confirmation.
- No KiCad CLI parse/DRC, routing feasibility proof or 3D assembly test has been run.
- Not fabrication-ready.

## Next steps
1. Confirm actual 805 contact pin dimensions/hole recommendations.
2. Build and compare 805 oblong land candidates with annular-ring calculations.
3. Build JP_PAD 1.60 mm pad candidate.
4. Build J_SEL 2×4 1.60 mm pad candidate and compare reliable alternatives.
5. Apply candidate footprints only to a copy of Variant 2, then repeat pad geometry and routing corridor checks.

R4.22 records the pad-geometry direction without altering the preserved PCB placement baseline.
