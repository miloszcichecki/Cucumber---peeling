# MAINBOARD Variant 2 — pad geometry revision proposal R0.1
Date: 2026-12-08
Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Starting Restore Master: R4.21 (`5b569612ed00691aa823371b27e627832c4c4029`)

## 1. User-approved design direction

The current footprint pad sizes are not frozen. The next footprint revision should improve routing clearances while retaining reliable through-hole soldering and mechanical strength.

- DIP-8 / DIP-14: retain 1.60 mm pads. Their 2.54 mm pitch gives a nominal 0.94 mm pad-edge gap. User accepts this as a fixed lead-pad exception. Do not route traces between DIP pads.
- J_SLOT1…J_SLOT4 (Hongqiwei 805 card interfaces): investigate oval/oblong pads instead of the current 2.20 mm square pads. The narrow dimension should be minimized only as far as the actual connector pin size, drill tolerance, annular ring, solderability and card insertion forces permit. The longer oval axis should be aligned with the useful mechanical/solder direction. Do not assume the existing 1.50 mm drill can be retained while shrinking pad width to 1.60 mm: that would leave only 0.05 mm radial annular copper on the narrow axis and is not acceptable for a reliable home-etched THT board.
- JP_PAD: test 1.60 mm pads instead of 1.80 mm. At 2.54 mm pitch this increases nominal adjacent pad-edge gap from 0.74 mm to 0.94 mm. Confirm hole size against the actual pin section; a 1.00 mm drill with 1.60 mm pad leaves 0.30 mm nominal radial annular ring.
- J_SEL: current 2×4 footprint is not sacred. First test 1.60 mm pads on the existing 2.54 mm grid, with 1.02 mm drill if supported by the actual mating header pin. This gives 0.94 mm nominal adjacent pad-edge gap and 0.29 mm nominal radial annular ring. Also compare alternative 2×4 connector families/footprints on real pad and housing geometry. Keep one 2×4 connector as preferred architecture unless a genuine routing/mechanical collision disproves it.

## 2. Important manufacturing constraint — oval pads

An oval pad improves soldering land length in one direction, but its *narrow width* determines the remaining copper clearance and annular ring. For a through-hole drill diameter D and narrow pad width W, nominal radial ring is (W − D)/2.

Examples:
- W=1.60 mm, D=1.00 mm → 0.30 mm nominal ring.
- W=1.60 mm, D=1.50 mm → 0.05 mm nominal ring (reject).
- W=2.10 mm, D=1.50 mm → 0.30 mm nominal ring.

Therefore the 805 redesign cannot be finalized until the actual Hongqiwei 805 contact/pin dimensions and recommended PCB hole are confirmed. If the actual pin permits a smaller drill, a narrower oval may work; if it requires a 1.50 mm hole, the oval's narrow axis must remain around 2.10 mm to preserve a 0.30 mm nominal ring. The connector's mechanical retention is not determined by the pad alone: inspect solder fillet, pin fit, housing support, two-row support and card insertion/extraction loads.

## 3. Clearance arithmetic

At 2.54 mm pitch:
- 2.20 mm pad → 0.34 mm nominal pad-edge gap.
- 1.80 mm pad → 0.74 mm nominal pad-edge gap.
- 1.70 mm pad → 0.84 mm nominal pad-edge gap.
- 1.60 mm pad → 0.94 mm nominal pad-edge gap.

A 0.94 mm pad gap is still 0.06 mm below the 1.00 mm track copper-edge clearance target. This is a fixed pad-to-pad exception, not a trace clearance waiver. No trace may be routed between these adjacent pads. Trace width and trace-to-trace/trace-to-pad clearance remain ≥1.00 mm absolute minimum.

## 4. Candidate 2×4 selector header

Amphenol FCI 75869-132LF remains a viable baseline: official manufacturer data describes an active straight, vertical, shrouded 8-position, 2-row, 2.54 mm THT header, with recommended Ø1.02 mm PCB holes and a 3.05 mm solder tail. Its published recommended hole pattern is Ø1.02 mm at 2.54 mm pitch. The current custom pad size is 1.70 mm; test a 1.60 mm pad only after verifying the header tail and annular ring on the manufacturer drawing. Manufacturer page: https://www.amphenol-cs.com/product/75869132lf.html. Manufacturer drawing: https://datasheet.octopart.com/75869-132LF-Amphenol-Communications-Solutions-datasheet-13479546.pdf.

Do not confuse the connector's recommended hole diameter with pad diameter. The final footprint must use the exact contact pitch and correct row/column pin numbering. The mating receptacle and cable bend/strain relief still require mechanical validation.

## 5. Updated pad-revision sequence

1. Retrieve the exact Hongqiwei 805 connector data/drawing and establish contact pin width, pin thickness, recommended hole and insertion loads.
2. Generate an 805 pad comparison: existing 2.20×2.20 mm / Ø1.50 mm drill versus feasible oblong alternatives with annular-ring calculation and pad-to-pad gap.
3. Generate JP_PAD candidate at 1.60 mm pad and correct drill; verify no adjacent routing.
4. Generate J_SEL 2×4 candidate at 1.60 mm pads / Ø1.02 mm drill; compare at least one alternative 2×4 family with a smaller land pattern if a reliable source exists.
5. Apply candidate footprints to a copy of Variant 2 only; preserve the current placement base and Variant 1 untouched.
6. Re-run pad-to-pad geometry audit and broad routing-corridor study. Do not claim routing feasibility until actual tracks have been tested against 1.00 mm width and 1.00 mm copper-edge clearance.
7. Only then change placements or board outline if required.

## 6. Electrical/mechanical rules retained

- One external physical 1P8T selector, with eight independent feeds.
- Connector priority remains one 2×4, then two separate 4-pin connectors only if necessary, then four 2-pin connectors as last resort.
- F.Cu only; no B.Cu, vias or jumpers without explicit approval.
- Keep PWR_0V separate from AGND.
- C5/C6 remain underside direct-solder lands, no drill, F.Cu only.
- Track width ≥1.00 mm and copper-edge clearance ≥1.00 mm absolute minima; larger is preferred.

## 7. Validation state

This document records the approved direction and dimensional constraints. No footprint or PCB geometry has been modified in this revision. The exact 805 pin dimensions are still unverified, so no final 805 oval dimensions are claimed. No KiCad DRC, routing proof or 3D assembly test has been run.
