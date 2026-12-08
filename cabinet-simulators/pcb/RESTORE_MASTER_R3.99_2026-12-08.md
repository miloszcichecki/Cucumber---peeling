# RESTORE MASTER R3.99 — 2026-12-08 — notched cross-rack retainer clarified

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Previous restore master: R3.98
Previous checkpoint commit: `44811c13ae6f5c99ed4ca9a2cb0b77dcd6dee3d1`
This checkpoint includes retainer geometry clarification commit `ed00e1cb40e1a5af95ac09040e29618d85b374a0`.

## 1. Binding daughtercard orientation

- Daughtercard outline remains 58 × 175 mm.
- 58 mm is vertical (chassis Z); 175 mm is front-to-back (chassis Y).
- MAINBOARD is horizontal; cards stand vertically in the YZ plane.
- Cards insert downwards and are removed vertically upwards after opening the top cover and removing the shared retainer.

## 2. User clarification — common notched aluminium retainer

The retainer is a **cross-rack notched comb/flat bar**, not a narrow strip:
- 5 mm thick.
- Approximately 30 mm wide.
- Length across the rack width, set by the measured internal side-to-side span and end supports (not automatically the nominal 482.6 mm 19-inch front-panel width).
- Notches align with each daughtercard plane.
- The notches restrain lateral rocking and prevent cards lifting out of the MAINBOARD sockets.
- Nominal clearance between bar top and inside top cover: 10 mm.

For provisional stack-up, 5 mm is treated as vertical Z thickness and 30 mm as front-to-back Y width. This assumed orientation must be checked in the final assembly drawing. Notch throat, depth, profile, engagement height and end supports remain open pending actual card top-edge keepouts and measured card-plane coordinates.

## 3. Provisional 2U stack budget

- Standard 2U external height: 88.9 mm.
- Assumed top/bottom sheet thickness: 1.2 mm each; sensitivity 1.0–1.5 mm.
- Estimated internal clear height: 85.9–86.9 mm, nominal 86.5 mm.
- Card + retainer + top-cover gap: 58 + 5 + 10 = **73 mm**.
- Remainder below socket seating datum: 12.9–13.9 mm, nominal **13.5 mm**.

The remainder must accommodate socket vertical projection, MAINBOARD 1.6 mm thickness, support/bracket height, fasteners and tolerances. The 805 socket vertical projection is still unknown. Seller listing dimensions 53 × 8.7 × 16.3 mm do not establish which dimension is vertical. No support height or mounting coordinates are frozen.

## 4. MAINBOARD mounting status

- MAINBOARD R0.3 outline 140 × 170 mm, 1.6 mm thick.
- Four placeholder socket centres unchanged: X=24.0, 50.6, 77.2, 103.8 mm; Y=137.0 mm.
- Actual PCB contains zero NPTH mounting holes; NPTH drill export is empty.
- Four-point non-collinear support layout remains a concept only.
- Left-edge copper corridor and right-middle selector/harness constraints must be respected.
- No PCB geometry, copper, footprint placement, electrical topology or fabrication exports changed.

## 5. Files and checkpoints

- `MAINBOARD_CHASSIS_MOUNTING_STUDY_R0.1.md`: no mounting holes, copper constraints and missing chassis datum.
- `2U_VERTICAL_STACKUP_AND_MAINBOARD_MOUNTING_ENVELOPE_R0.1.md`: updated to R0.2 content; defines 5 × approx. 30 mm cross-rack notched retainer and provisional stack budget.
- `RESTORE_MASTER_R3.98_2026-12-08.md`: previous stack-up checkpoint.

## 6. Open mechanical work

1. Measure actual 805 connector vertical projection from MAINBOARD plane to card seating datum.
2. Establish real chassis internal width, floor datum, top-cover returns and support locations.
3. Solve low-profile MAINBOARD support/bracket arrangement within the 12.9–13.9 mm nominally available below socket seating datum.
4. Dimension the cross-rack retainer end supports and notches using actual card thickness, top-edge component keepout and card-plane X positions.
5. Verify the retainer does not touch the top cover and that it can be removed before vertical card extraction.
6. Verify all four cards' insertion/removal swept volumes and front-panel/rear-cable clearances.
7. Only then add MAINBOARD NPTH mounting holes and generate updated drill/gerber exports.

## 7. Release disposition

- Card orientation and 58 × 175 mm envelope: **preserved**.
- 5 mm × approx. 30 mm cross-rack notched retainer: **geometry clarified, detailed notch design open**.
- 10 mm nominal retainer-to-cover clearance: **assumed**.
- 2U stack budget: **provisional calculation, not fit proof**.
- MAINBOARD chassis mounting holes: **not added; not released**.
- 805 socket vertical datum: **open critical dependency**.
- Complete mechanical assembly: **not yet passed**.
- Fabrication release: **NOT AUTHORIZED**.
