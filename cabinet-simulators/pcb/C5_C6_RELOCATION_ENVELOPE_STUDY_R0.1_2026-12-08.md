# C5/C6 relocation envelope study R0.1 — 2026-12-08

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Source PCB: `cabinet-simulators/pcb/MAINBOARD_4SLOT_MOUNTING_CANDIDATE_R0.4.kicad_pcb`
Source blob SHA: `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`

## Scope

This is a geometry-only study of how far C5 and C6 can be moved/rotated so their bodies no longer intersect the bare vertical CAB-card planes. It does not claim that the four affected electrical nets have been rerouted.

## Verified baseline

- Slot/card center planes: X=24.0 and 50.6 mm for slots 1 and 2.
- Card PCB thickness: 1.6 mm; facing card surfaces are X=24.8 and X=49.8 mm.
- Card pitch: 26.6 mm; clear gap between bare card surfaces: 25.0 mm.
- C5 center: (30,68), rotation 0°. Body: 22 mm along local X, 11.5 mm along local Y, 19.6 mm high.
- C6 center: (30,89), rotation 0°. Same body dimensions.
- Current body X projection is approximately 19.0…41.0 mm. It overlaps the slot-1 card plane at X=24.0 by 5.0 mm (or the facing card surface at X=24.8 by 5.8 mm).

## Candidate placement within the slot-1/slot-2 gap

Rotate both capacitors to 90° and use:
- C5 center: (36.8,63.0)
- C6 center: (36.8,91.0)

With the body width rotated to 11.5 mm across X, each body projects approximately:
- X=31.05…42.55 mm
- C5 Y=52…74 mm
- C6 Y=80…102 mm

Resulting bare-card clearances:
- To slot-1 facing surface X=24.8: 6.25 mm.
- To slot-2 facing surface X=49.8: 7.25 mm.
- Minimum body-to-card-surface clearance: 6.25 mm.
- Remaining nominal inter-card gap outside the body: 25.0 - 11.5 = 13.5 mm total, split 6.25/7.25 mm at this slightly off-center placement.

This removes the capacitor body from both bare card planes with a useful geometric margin. Relative to the original C5/C6 placement, the worst overlap of the body with the slot-1 card surface (5.8 mm) becomes a 6.25 mm positive clearance: approximately 12.05 mm of net clearance improvement.

## Why X=36.8 mm rather than the exact gap center

The geometric center between card planes is X=37.3 mm. However, the existing PWR_0V vertical track is at X=38.4983 mm. The rotated capacitor pads lie on the footprint centerline X.

For 2.4 mm diameter pads, 0.2 mm track width and an assumed 0.2 mm minimum copper clearance:
- At X=36.8, pad-to-PWR_0V track edge clearance is approximately 0.398 mm.
- At X=37.0, it falls to approximately 0.198 mm, marginally below the assumed 0.2 mm rule.
- Thus X=36.8 is a more defensible first placement trial than the exact geometric center. Confirm the actual board clearance rule before any PCB edit.

The PWR_0V track passes beneath the projected capacitor body in XY. This is not automatically a mechanical collision because the copper is flush with the PCB and the capacitor body is elevated; nevertheless, confirm the actual capacitor body's underside/lead geometry and solder access. The pad-to-track clearance above is the relevant electrical constraint at the pad locations.

## Pad coordinates for the proposed 90° orientation

Assuming the verified KiCad positive-angle mapping used in the existing relocation study:
- C5 pad 1 / LINE_HOT: (36.8,53.0)
- C5 pad 2 / LINE_HOT_AC: (36.8,73.0)
- C6 pad 1 / LINE_COLD: (36.8,81.0)
- C6 pad 2 / LINE_COLD_AC: (36.8,101.0)

## Other local placement checks

Static body-envelope comparison indicates:
- C5/C6 bodies remain separated from each other by approximately 6 mm in Y.
- C5 is approximately 2.5 mm clear in Y from the nearby C1 body envelope.
- The rotated bodies approach the R4/R5 resistor footprint regions but do not overlap their nominal body envelopes; exact assembly/soldering clearance still needs review.
- No other component was moved as part of this study.

## Conclusion

The best current geometry-only candidate is to rotate C5/C6 to 90° and move their centers to X=36.8 mm, keeping Y=63 and 91 mm. This clears both bare card planes by at least 6.25 mm and preserves a 13.5 mm nominal residual gap around the capacitor bodies.

This does **not** yet prove that the placement is electrically routable. Nets 12, 13, 7 and 8 still require explicit single-layer F.Cu escape routes around the existing -12V and PWR_0V rails, with all copper clearances checked. In particular, the net-13 and net-8 routes must get around the connected PWR_0V rail/diagonal network. Do not edit the production candidate until all four routes are demonstrated.

No PCB footprint or track was modified. No KiCad DRC, 3D Viewer, or physical fit check was run. The later CAB-card component layouts are unfinished, so the 6.25/7.25 mm values are clearances to bare card surfaces only, not guaranteed final assembly clearances.
