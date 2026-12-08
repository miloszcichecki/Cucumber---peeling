# C5/C6 lying-flat option and toner-transfer track-width study R0.1 — 2026-12-08

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Source PCB: `cabinet-simulators/pcb/MAINBOARD_4SLOT_MOUNTING_CANDIDATE_R0.4.kicad_pcb`
Source blob SHA: `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`

## 1. Verified capacitor data

C5/C6 are SR PASSIVES MPEM-4U7R20/100:
- body: 22 x 11.5 x 19.6 mm;
- lead pitch: 20 mm;
- lead diameter: 0.8 mm;
- through-hole mounting.

Sources:
- TME product specification: https://www.tme.eu/pl/details/mpem-4u7r20_100/kondensatory-foliowe-tht/sr-passives/
- SR PASSIVES MPEM datasheet dimensions: https://panda-bg.com/datasheet/2719-120927-Polyester-Film-Capacitor-MPEM-SR-PASSIVES.pdf

The footprint currently models the body standing upright: 22 mm along local X, 11.5 mm along local Y, 19.6 mm above the PCB. A genuine lying-flat installation requires bending the THT leads and mechanically supporting the body; it is not represented by merely changing the KiCad footprint angle.

## 2. Promising lying-flat orientation (geometry trial only)

Roll the capacitor onto the 11.5 mm-thick side so its height above MAINBOARD becomes approximately 11.5 mm. Rotate its lead axis to run along board Y (90° footprint orientation).

Trial centers:
- C5: (35.6, 64.0), 90°;
- C6: (35.6, 92.0), 90°.

Assuming the body lies with 19.6 mm across X and 22 mm along Y:
- C5 body envelope: X=25.8…45.4, Y=53…75 mm;
- C6 body envelope: X=25.8…45.4, Y=81…103 mm;
- height above MAINBOARD: approximately 11.5 mm, excluding lead bend/support details.

Slot card facing surfaces are X=24.8 and X=49.8 mm:
- clearance to slot-1 card surface: 1.0 mm;
- clearance to slot-2 card surface: 4.4 mm.
This is a tight fit, especially at slot 1; tolerances and the future card-side components may consume this space. It is not a guaranteed assembled clearance.

Nearest R4/R5 pad centers are (46.92,68) and (46.92,89). With a 0.8 mm pad radius and the capacitor body ending at X=45.4, nominal body-to-pad-edge clearance is about 0.72 mm. The resistor body begins farther to the right, but soldering access and actual lead bends must be checked. The C5/C6 body envelopes are separated by 6 mm in Y.

For this 90° lead-axis arrangement, approximate pad centers (using the board's current 90° mapping) are:
- C5: (35.6,54) and (35.6,74);
- C6: (35.6,82) and (35.6,102).

This candidate is more promising than lying the body with its 22 mm dimension across X at the original Y coordinates: that orientation puts the C5/C6 pad positions too close to the existing R4/R5 pad rows and overlaps the C1 body region in the simple body-envelope check.

## 3. Comparison with upright rotated option

The earlier upright rotated candidate (centers X=36.8, Y=63/91, 90°) has:
- body width across X: 11.5 mm;
- bare-card surface clearances: 6.25 mm and 7.25 mm;
- body height above MAINBOARD: 19.6 mm.

The lying-flat candidate has:
- body width across X: 19.6 mm;
- bare-card surface clearances: 1.0 mm and 4.4 mm;
- body height above MAINBOARD: approximately 11.5 mm.

Thus lying-flat reduces height by approximately 8.1 mm, but uses 8.1 mm more of the inter-card gap width and leaves only 1.0 mm to the slot-1 card surface. It may be preferable if the vertical height envelope is the dominant constraint, but it is mechanically less forgiving and requires a reserved low-profile/no-component region on the facing CAB-card side.

## 4. Track-width audit — serious fabrication concern

The source PCB contains 763 F.Cu track segments:
- 755 segments at 0.20 mm (98.95%);
- 7 segments at 0.45 mm;
- 1 segment at 0.15 mm.

Therefore the concern is not limited to the four proposed C5/C6 escape routes: almost the entire existing routed board uses 0.20 mm tracks. For a home toner-transfer/etch process, this is an unnecessarily fragile baseline. A sensible redesign target is at least 0.40 mm for ordinary signal tracks and preferably around 0.50 mm where the geometry permits; power/return trunks should be wider as current and available space allow. These are design targets, not a guarantee of any particular home process yield.

Do not simply globally widen all tracks: the board is single-sided and dense, so this may create shorts or make the topology unroutable. Reassess routing architecture and clearances systematically. Any unavoidable sub-0.4 mm exception must be explicitly identified and justified; if it cannot be avoided, consider a manufacturing/process change rather than silently accepting many fragile traces.

## 5. Conclusion / next action

- The lying-flat arrangement is a real candidate worth comparing against the upright X=36.8 option.
- It reduces capacitor height from 19.6 to about 11.5 mm, but the minimum bare-card clearance falls to 1.0 mm and the R4/R5 pad-edge clearance is only about 0.72 mm.
- Do not change the PCB footprint or tracks yet. Confirm lead-bend geometry and mechanical support with the actual capacitor, and later reserve the required low-profile region on the facing CAB card.
- Before accepting either capacitor placement, route nets 12,13,7,8 and reassess the entire board with a toner-transfer-friendly track-width target. Current 0.20 mm track prevalence is not acceptable as an unexamined fabrication assumption.

No PCB footprint or track was modified. No KiCad DRC, 3D Viewer, or physical fit check was run.
