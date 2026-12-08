# RESTORE MASTER R4.12 — 2026-12-08 — rear selector placement study

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Previous restore master: R4.07
Source electrical/mechanical PCB candidate: `cabinet-simulators/pcb/MAINBOARD_4SLOT_MOUNTING_CANDIDATE_R0.4.kicad_pcb`
Source PCB blob SHA at restore point: `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`

## 1. User-confirmed mechanical envelope

- CAB card: **50 mm vertical height × 200 mm front-to-back depth**.
- MAINBOARD outline candidate: **140 × 170 mm**, PCB thickness 1.6 mm.
- CAB cards are vertical, inserted into 805 sockets on the horizontal MAINBOARD.
- Four slot center X positions: J_SLOT1=24.0 mm, J_SLOT2=50.6 mm, J_SLOT3=77.2 mm, J_SLOT4=103.8 mm; pitch 26.6 mm.
- Card depth datum is centered on slot Y=137 mm, giving card extent Y=37…237 mm.
- Working connector insertion height: 16 mm; card tongue includes 2 mm overtravel. Therefore card lower edge is provisionally **18 mm above MAINBOARD**.
- MAINBOARD components up to 16 mm high are acceptable in the card plane under the current 2 mm nominal clearance allowance. Verify unusual real component heights when exact parts are selected.
- Connector 805 physical sample is not yet available; 16 mm is a working assumption to be verified against the delivered connector.

## 2. Mechanical conclusion — only C5 and C6 are mandatory candidates

The vertical-clearance recheck R0.2 establishes:
- C5 and C6 have body dimensions approximately 22 × 11.5 × 19.6 mm. At the current card lower edge of 18 mm they protrude into the card envelope by about 1.6 mm.
- R4/R5, R1/R2/R3/R8, C1/C2/C7/C8, U6/U7, JP_PAD and other low-profile parts are not to be moved merely because their XY footprints overlap the card projection. Their actual/typical heights are below the 16 mm limit.
- Do not relocate components unnecessarily.
- Preferred first attempt: relocate and rotate only C5/C6. Proposed trial centers/orientations:
  - C5 center (35.5, 63.0), rotated 90°.
  - C6 center (35.5, 91.0), rotated 90°.
  - Approximate body extents after rotation: C5 X=29.75…41.25, Y=52…74; C6 X=29.75…41.25, Y=80…102.
  - This clears the four card planes at X=24.0, 50.6, 77.2, 103.8 mm in the static XY estimate.
- If electrically safe single-layer rerouting cannot be achieved without compromising clearances/topology, do not force the relocation. Revisit card notches as a mechanical fallback, with user approval.

## 3. Electrical nets and pad mapping for trial placement

Source footprint centers/orientation:
- C5 currently (30,68), rotation 90°.
- C6 currently (30,89), rotation 90°.

At proposed center/orientation after a further +90° rotation (verify KiCad angle convention from source file before editing):
- C5 pad1 LINE_HOT (net 12) -> approximately (35.5,53); pad2 LINE_HOT_AC (net 13) -> (35.5,73).
- C6 pad1 LINE_COLD (net 7) -> approximately (35.5,81); pad2 LINE_COLD_AC (net 8) -> (35.5,101).

Existing nearby F.Cu routing and obstacles from prior static inspection:
- Net12 old C5 pad route via (10.9017,77.0983), (10.095,77.0983), (10.095,78.5).
- Net13 old C5 pad route links toward R4 (46.92,68), R5 (46.92,89), R2 (52.92,106).
- Net7 old C6 pad route via (13.905,82.905), (13.905,78.5).
- Net8 old C6 pad route via (40,98.994), onward toward R3 (52.92,116).
- Nearby vertical F.Cu rails: net2 (-12V) at X=26.195, Y≈50…107.7379; net19 (PWR_0V) at X=21.6505, Y≈54.9005…89.733 and X=38.4983, Y≈50.5754…103.1717.
- Simple direct reroutes from proposed new pads cross/violate these rails. Route around them or revise trial placement; never leave old tracks attached to obsolete pad coordinates and never create shorts/clearance violations.

## 4. Required next actions

1. Re-fetch the source PCB on this branch and verify its current blob SHA before editing.
2. Parse exact C5/C6 footprint blocks, pad coordinates, rotations, track segments, vias, zones, and net assignments. Confirm KiCad rotation/pad mapping from actual file rather than relying solely on the approximate mapping above.
3. Trial-place only C5/C6. Do not move any other component.
4. Re-route all four affected nets (12,13,7,8) on F.Cu, preserving the existing single-sided routing constraint and checking clearance against -12V and PWR_0V rails plus all pads/tracks.
5. Check the entire edited PCB text structurally; verify no orphaned old track endpoints, no wrong net assignments, no duplicated/shorted segments, and no unintended footprint changes.
6. If a valid route cannot be constructed, preserve the unmodified source PCB and report the exact obstruction. Do not commit an electrically broken board.
7. If routing is valid by static inspection, save a new candidate PCB under a new filename (never overwrite R0.4 baseline), and create a report clearly stating that this is not a KiCad DRC/3D Viewer pass unless those tools were actually run.
8. Keep the notch-in-card concept as fallback only; dimensions and notch positions require separate mechanical review and user approval.

## 5. Explicitly not yet verified

- Actual usable contact depth/height of the delivered 805 connector.
- Full 3D component-to-card collision check.
- KiCad DRC and 3D Viewer collision check.
- Physical card insertion, retainer fit, solder access and enclosure lid clearance.
- No PCB modifications are implied by this restore document; this file records the exact next work and safety constraints.

## 6. Related records

- `MAINBOARD_VERTICAL_CLEARANCE_RECHECK_R0.2_2026-12-08.md`
- `MAINBOARD_CARD_INSERTION_RELOCATION_STUDY_R0.1_2026-12-08.md`
- `CAB_CARD_805_TONGUE_LIFT_CALC_R0.1_2026-12-08.md`
- Previous restore: `RESTORE_MASTER_R4.03_2026-12-08.md`

Restore intent: resume by attempting a careful C5/C6-only rotation/relocation and electrical reroute. If infeasible, stop and evaluate card notches instead of forcing an unsafe PCB edit.


## 7. First C5/C6 rotation/routing feasibility attempt — 2026-12-08

The source PCB was re-fetched and confirmed unchanged at blob SHA `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`.

Verified from the actual KiCad file:
- C5 is currently centered at (30,68), with no explicit rotation angle (0°); pad 1 is at (20,68), net 12 LINE_HOT; pad 2 is at (40,68), net 13 LINE_HOT_AC.
- C6 is currently centered at (30,89), with no explicit rotation angle (0°); pad 1 is at (20,89), net 7 LINE_COLD; pad 2 is at (40,89), net 8 LINE_COLD_AC.
- Thus the proposed 90° orientation is a real 0° -> 90° rotation, not an additional 90° turn from an existing 90° placement.
- Proposed centers (35.5,63) and (35.5,91) yield the intended vertical pad pairs (35.5,53)/(35.5,73) and (35.5,81)/(35.5,101), subject to KiCad's positive-angle convention already assumed in the relocation study.

Static routing obstruction confirmed in F.Cu:
- Net 19 PWR_0V has a continuous rail at X=38.4983 from Y=50.5754 to 103.1717, connected at its upper end to a diagonal segment from (28.5833,40.6604) and at its lower end to a diagonal segment ending at (52.4583,117.1317).
- The proposed C5/C6 pads for nets 13 and 8 lie left of X=38.4983, while their existing downstream circuitry (R4/R3) lies right of it. Both nets therefore need to go around an end of this connected PWR_0V barrier; a direct route would cross PWR_0V.
- The other two nets also have tight escape constraints around the -12V rail at X=26.195 (Y=50…107.7379) and the PWR_0V rail at X=21.6505 (Y=54.9005…89.733).
- The net-8 destination R3 pad at (52.92,116) is already close to the PWR_0V diagonal endpoint (52.4583,117.1317); estimated center distance is about 1.22 mm, leaving only about 0.32 mm between a 1.6 mm pad edge and a 0.2 mm track edge before any new route is added.

Decision for this attempt:
- No footprint or track was modified. No half-routed PCB candidate was created or committed.
- The proposed 35.5 mm X placements are mechanically plausible, but a safe four-net single-layer reroute has not yet been demonstrated. The PWR_0V connected rail/diagonals are the dominant obstacle.
- Do not interpret the rotation trial as completed. Continue with a route-around-end feasibility sketch or evaluate a different C5/C6 center that places both pads and their destination circuitry on the same side of the PWR_0V barrier.
- If a safe route cannot be achieved without moving unrelated parts or violating single-sided construction, stop and evaluate approved notches in the CAB card. Do not silently add vias, jumpers, second-layer copper, or alter the electrical topology.

This was a static text/geometry inspection only. KiCad DRC, 3D Viewer, and physical fit were not run.


## 8. Inter-card routing corridor review — 2026-12-08

User proposed using curved/arched routes in the free space between adjacent vertical CAB cards rather than straight routes.

Measured nominal geometry:
- Adjacent slot/card centerline pitch = 26.6 mm.
- Assuming 1.6 mm card PCB thickness, clear gap between facing card surfaces = approximately **25.0 mm**.
- With proposed rotated C5/C6 body width ≈11.5 mm across X, the nominal remaining width around each body is ≈13.5 mm total, or ≈6.75 mm per side if centered.
- This is a useful amount of routing space in principle. Curved tracks are allowed in KiCad and can be implemented as short angled segments or arcs; arcs do not bypass electrical clearance requirements.

Important actual copper geometry found in the source PCB:
- In the slot-1/slot-2 corridor, the -12V net 2 rail runs at X=26.195 from Y=50 to 107.7379 mm.
- The PWR_0V net 19 rail runs at X=38.4983 from Y=50.5754 to 103.1717 mm, with a diagonal net-19 connection from (28.5833,40.6604) to (38.4983,50.5754), and another diagonal continuation from (38.4983,103.1717) to (52.4583,117.1317).
- Therefore the usable space is not one uninterrupted 25 mm routing lane: these existing power tracks divide it into narrow sub-corridors and the diagonal ground connections constrain the upper/lower bypasses.
- The proposed rotated capacitor body envelope X≈29.75…41.25 overlaps the X=38.4983 PWR_0V track in XY. This is not automatically a 3D collision because the capacitor body may stand above the PCB, but it is a placement/copper-under-body condition that must be checked against the real capacitor body/lead geometry and soldering access before accepting the placement.
- A simple arc around the middle of the vertical PWR_0V rail cannot cross the rail; the signal must route around a connected endpoint/diagonal network or the capacitor/track geometry must be changed.
- There is still a plausible avenue to investigate: curved/angled escape paths through the local gaps around the ends of the power-track barrier, while staying clear of net 2 and net 19. No proof of a complete legal four-net route has been made yet.

Status:
- The inter-card gap is wide enough to justify trying shaped routes; it is not yet evidence that all four nets can be routed safely.
- No PCB footprint or track was changed in this review.
- Next: construct an explicit coordinate-level route sketch for each of nets 12, 13, 7 and 8, including track width and clearance envelopes, and check whether the end-bypass corridors remain open. If the route needs a jumper, via, second copper layer, or unrelated component movement, stop and ask before introducing it.
- DRC, 3D Viewer and physical verification remain unperformed.


## 9. Cross-board mechanical envelope requirement — MAINBOARD routes vs CAB-card components

User explicitly flagged that the free gap between adjacent CAB cards cannot be treated as empty by default: the vertical CAB cards will themselves carry components, leads, solder joints and possibly connectors. Any proposed MAINBOARD routes must eventually be checked against the installed card assembly, not only against the nominal card PCB planes.

Mandatory design rules:
1. Model each CAB card as a 3D occupied envelope: 1.6 mm PCB substrate, component bodies on both faces, lead protrusions, solder fillets, connectors, and assembly tolerance.
2. Distinguish component height normal to the CAB PCB (projects into the inter-card gap), footprint placement along card depth/height, through-hole lead and solder protrusion on the opposite face, and card insertion/removal sweep.
3. Do not assume the nominal 25 mm between bare card faces is all available for MAINBOARD components or wiring.
4. Where needed, reserve a no-component zone or a documented low-profile-only zone on the relevant CAB-card face. Do not impose a blanket keep-out until actual CAB-card layouts are developed.
5. The immediate C5/C6 relocation study is allowed to proceed using bare card planes as the first geometric envelope; its clearance figures must be labelled provisional until the CAB-card layouts exist.
6. Before finalizing MAINBOARD placement/routing, cross-check both facing CAB-card sides and their lead/solder protrusions.

## 10. C5/C6 bare-card-plane relocation envelope study — 2026-12-08

Source PCB re-fetched and confirmed at blob SHA `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`. No PCB edits made.

Geometry-only result:
- Slot-1 and slot-2 card planes are X=24.0 and X=50.6 mm; with 1.6 mm cards, facing surfaces are X=24.8 and X=49.8 mm. Bare-surface gap = 25.0 mm.
- Current C5/C6 are at X=30, 0°; their 22 mm body width projects X≈19…41 mm, overlapping the slot-1 card plane by 5.0 mm (5.8 mm relative to its facing surface).
- Trial C5 center (36.8,63), C6 center (36.8,91), both rotated 90°, projects body width X≈31.05…42.55 mm.
- This gives 6.25 mm clearance to slot-1 facing surface and 7.25 mm to slot-2 facing surface. Nominal residual gap around the 11.5 mm body width is 13.5 mm total.
- Relative to the existing slot-1 surface overlap of 5.8 mm, the candidate yields 6.25 mm positive clearance: approximately 12.05 mm net clearance improvement.
- X=36.8 is chosen instead of exact gap center X=37.3 because the PWR_0V track at X=38.4983 lies close to the rotated pad centerline. With 2.4 mm pads, 0.2 mm track width and assumed 0.2 mm clearance, pad-to-track edge clearance is approximately 0.398 mm at X=36.8; at X=37.0 it is approximately 0.198 mm and therefore marginally below that assumed rule.
- Candidate pad centers under the existing rotation convention: C5 net12 (36.8,53), net13 (36.8,73); C6 net7 (36.8,81), net8 (36.8,101).
- The PWR_0V copper rail passes beneath the projected body envelope in XY; this is not automatically a mechanical collision, but real underside/lead/solder access must be checked.

Report: `cabinet-simulators/pcb/C5_C6_RELOCATION_ENVELOPE_STUDY_R0.1_2026-12-08.md`

Important limitation:
- This clears the **bare card planes only**. CAB-card component layouts are unfinished, so the final assembly clearance is not known.
- The four affected nets (12,13,7,8) have not yet been rerouted. The PWR_0V connected rail/diagonals and -12V rail remain routing obstacles.
- No footprint or track was modified. No KiCad DRC, 3D Viewer, or physical check was run.

Next action: use this X=36.8 placement as a geometry candidate and test explicit single-layer F.Cu escape routes for all four nets. If the route cannot be completed without violating clearance/topology, stop and report the exact obstruction; do not force a PCB edit.


## 11. C5/C6 lying-flat alternative and toner-transfer track-width audit — 2026-12-08

Source PCB re-fetched at blob SHA `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`. No PCB edits made.

Verified capacitor dimensions from TME/SR PASSIVES data:
- MPEM-4U7R20/100 body 22 × 11.5 × 19.6 mm, lead pitch 20 mm, lead diameter 0.8 mm.
- Sources: https://www.tme.eu/pl/details/mpem-4u7r20_100/kondensatory-foliowe-tht/sr-passives/ and https://panda-bg.com/datasheet/2719-120927-Polyester-Film-Capacitor-MPEM-SR-PASSIVES.pdf

Promising lying-flat geometry trial:
- C5 center (35.6,64), 90°; C6 center (35.6,92), 90°.
- Roll body onto 11.5 mm-thick side; body envelope in XY is assumed 19.6 mm across X × 22 mm along Y; height above MAINBOARD approximately 11.5 mm.
- C5 body X=25.8…45.4, Y=53…75; C6 X=25.8…45.4, Y=81…103.
- Relative to card facing surfaces X=24.8 and49.8: 1.0 mm clearance to slot 1 and4.4 mm to slot 2.
- R4/R5 pad centers (46.92,68)/(46.92,89); with 0.8 mm pad radius, nominal body-to-pad-edge clearance about0.72 mm.
- Body-to-body Y gap about6 mm.
- Approximate rotated pad coordinates: C5 (35.6,54)/(35.6,74); C6 (35.6,82)/(35.6,102).
- This lowers component height from19.6 to~11.5 mm, but is mechanically tighter than upright rotated placement (bare card clearances6.25/7.25 mm). Future CAB card must reserve low-profile/no-component region on the facing side if this option is selected.
- A different lying orientation with 22 mm across X at the original Y rows is less promising due to R4/R5 pad proximity and overlap with C1 body region.

Track-width audit of source PCB:
- 763 F.Cu segments total: 755 at0.20 mm (98.95%), 7 at0.45 mm, 1 at0.15 mm.
- This is a board-wide home toner-transfer concern, not just a local C5/C6 reroute issue.
- Redesign target: >=0.40 mm ordinary signals, preferably about0.50 mm where geometry allows; wider power/return trunks according to current. Do not globally widen blindly; single-sided routing density may make that impossible. Explicitly identify/justify any narrow exceptions or reconsider manufacturing process.

Detailed report: `cabinet-simulators/pcb/C5_C6_LYING_FLAT_AND_TRACE_WIDTH_STUDY_R0.1_2026-12-08.md`

No PCB footprint or track was modified. No KiCad DRC, 3D Viewer, or physical fit check was run. Next: compare this low-profile placement against upright X=36.8 candidate, then attempt all four routes with fabrication-appropriate widths. No placement is accepted until electrical routing and clearance checks are complete.


## 12. User-confirmed home toner-transfer fabrication rules — 2026-12-08

The user clarified that the board is to be fabricated by **home toner transfer and chemical etching**, not by a professional PCB service. The earlier proposed 0.40–0.50 mm track target is therefore superseded and is not acceptable as the new design baseline.

Mandatory conservative design rules for MAINBOARD and future home-made boards:

- **Minimum copper track width: 1.00 mm.**
- **Minimum copper-to-copper edge clearance: 1.00 mm.**
- Apply the clearance rule to track-to-track and, wherever geometry permits, track-to-pad / pad-to-pad / copper-to-other-copper relationships; do not rely on narrow clearances merely because the CAD default allows them.
- Prefer wider tracks and larger clearances wherever the layout permits, especially on power and return paths.
- Do not use 0.20 mm tracks or 0.20 mm gaps as routine design features. The previous R0.4 board audit (755/763 segments at 0.20 mm) identifies a board-wide redesign problem.
- The purpose is robust toner transfer and etching: reduce the risk of broken narrow traces, undercutting, residual copper bridges, and difficult manual inspection/cleanup.
- Do not globally widen the existing board mechanically or automatically. Re-plan placement and routing around the 1.00/1.00 mm constraints. If the single-sided topology cannot satisfy them, stop and present the exact congested nets/regions and viable architectural choices. Do not silently add jumpers, vias, a second copper layer, or change circuit topology.
- C5/C6 relocation trials must be re-evaluated under these stricter rules. A route that only works at 0.20–0.50 mm width or with less than 1.00 mm copper-edge clearance is **not a valid candidate**.
- Any future candidate PCB must include a static geometry audit reporting minimum track width and minimum copper-edge clearance, plus explicit exceptions (ideally none). KiCad DRC should be configured to match these fabrication rules when actually run.
- These are design targets for home fabrication, not a claim that every toner-transfer setup can reliably achieve them; a test coupon may still be useful before committing the full board.

Status at this restore point:
- The source PCB remains unchanged; no footprints or tracks have been edited.
- No complete reroute has been demonstrated under 1.00 mm track width / 1.00 mm copper clearance.
- No KiCad DRC, 3D Viewer, or physical etch test has been run.
- The previous 0.40–0.50 mm recommendation is superseded by this section.


## 13. MAINBOARD board-wide toner-transfer audit and outline flexibility — 2026-12-08

User confirmed that the MAINBOARD outline may be increased in the front-to-back enclosure direction if the required toner-transfer routing cannot be achieved on the existing board size. The existing 140 × 170 mm outline is a baseline, not a hard limit.

Source PCB `MAINBOARD_4SLOT_MOUNTING_CANDIDATE_R0.4.kicad_pcb` was re-fetched from this repository/branch and verified at blob SHA `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`.

Static text audit:
- Outline: 140 × 170 mm.
- 763 F.Cu segments, approximately 3,750.1 mm total routed length.
- Width histogram: 755 × 0.20 mm, 7 × 0.45 mm, 1 × 0.15 mm.
- All parsed routed segments are F.Cu; no B.Cu segments found in this segment audit.
- Coordinate envelope: X=6.92…126.81 mm, Y=10.00…150.86 mm.
- Coarse 20 × 20 mm binning shows heavy route concentration in X=100…120 mm, Y=80…140 mm, with 110 segments in the Y=120…140 bin and 93 in Y=100…120. This is a density indicator, not a DRC or proof of unroutability.

Implications:
- The source board is not suitable for the newly confirmed 1.00 mm track / 1.00 mm track-to-track gap fabrication rules. It requires a full routing redesign, not merely a local C5/C6 edit or automatic width inflation.
- Do not interpret the new gap rule as a claim that every fixed THT pad-to-pad spacing can be altered; component pad geometry must be treated separately.
- A longer front-to-back board may provide useful routing area only if components and functional blocks are deliberately redistributed into that area. Extending the outline alone will not solve congestion inside the existing routed field.
- Compare the current 170 mm depth with 185 mm and 200 mm candidates as exploratory dimensions; neither larger size is approved until mechanical and routing checks are complete.
- Preserve the four 805 slots at X=24.0, 50.6, 77.2, 103.8 mm, Y=137 mm, pitch 26.6 mm unless separately reviewed and approved.
- Check rack depth, mounting hardware, card insertion/removal, retainer, cable access and connector clearances for any enlarged outline.

New report:
`cabinet-simulators/pcb/MAINBOARD_TONER_TRANSFER_REDESIGN_AUDIT_R0.1_2026-12-08.md`

Current status:
- Connectivity/block map and alternative outline placement scenarios remain the next tasks.
- No PCB footprints/tracks/outline have been changed.
- No complete 1.00/1.00 mm route exists yet.
- No KiCad DRC, 3D Viewer or physical toner-transfer test was run.


## 14. MAINBOARD toner-transfer calculations R0.2 — 2026-12-08

User reconfirmed mandatory home toner-transfer targets:
- minimum F.Cu track width 1.00 mm;
- minimum edge-to-edge spacing between separate tracks 1.00 mm;
- wider tracks and larger gaps preferred.

New calculation report:
`cabinet-simulators/pcb/MAINBOARD_TONER_TRANSFER_REDESIGN_CALCULATIONS_R0.2_2026-12-08.md`
Commit: `b90a694b10b282cf5dcbe7dd7ed985e810004c30`.

Source PCB R0.4 was parsed together with `MAINBOARD_PAD_NETLIST_R0.3.csv`:
- 38 footprints;
- 114 active pad/net assignments across 27 nets;
- CSV active pad/net rows match PCB pad/net assignments exactly: 114/114, no mismatches or duplicate active pad keys;
- 763 F.Cu segments, approx. 3,750.1 mm total length;
- width histogram 755 × 0.20 mm, 7 × 0.45 mm, 1 × 0.15 mm.

Per-net routed loads:
- PWR_0V: 85 segments / 730.4 mm;
- +12V: 59 / 469.9 mm;
- -12V: 62 / 427.3 mm;
- AGND: 55 / 349.8 mm;
- CAB_INPUT: 76 / 261.9 mm;
- SLOT1_SIM_B_OUT: 39 / 227.0 mm;
- SLOT1_SIM_A_OUT: 25 / 171.3 mm.
The eight output feeds remain electrically independent until the external 1P8T selector.

The eight-output selector bundle requires at least 15 mm ideal corridor width at exactly 1.00 mm track width / 1.00 mm edge gap (8 mm copper + 7 mm gaps), excluding margins, pad escapes and bends. Existing source pad ordering appears monotonically aligned by slot number at J_SEL, so a no-crossing ordering may be possible in principle; this is not yet a completed-route proof.

Depth-area comparison at 140 mm board width:
- 140×170: 23,800 mm²;
- 140×185: 25,900 mm² (+2,100 mm² / 8.82%);
- 140×200: 28,000 mm² (+4,200 mm² / 17.65%).
Both 185 and 200 mm remain exploratory. The added Y=170…185/200 region lies within the CAB card depth envelope Y=37…237, so tall-part card-plane keepouts still apply. Extending the outline alone will not solve internal congestion.

Next step: create placement/block scenarios for 170/185/200 mm while retaining four slot centers X=24.0, 50.6, 77.2, 103.8 mm at Y=137 mm; reserve a 15 mm minimum output bundle; plan wide power/ground/CAB_INPUT trunks before detailed signal routing.

No PCB geometry changed; no new routing exists; no KiCad DRC, 3D Viewer or physical etch test was run.


## 15. Rear selector placement study R0.1 — 2026-12-08

New study:
`cabinet-simulators/pcb/MAINBOARD_REAR_SELECTOR_PLACEMENT_STUDY_R0.1_2026-12-08.md`
Commit: `3099cf132c70b78da3c744cf5ca738e5492f919c`.

A rear J_SEL placement was calculated using actual source/destination pad coordinates:
- Current output routes total approx. 890.6 mm; current endpoint Manhattan lower bound 880.2 mm.
- Rear J_SEL at (120,175), 180° on a 140×185 mm board yields total eight-output Manhattan lower bound approx. 685.1 mm, a 22.2% reduction vs current endpoints.
- Rear J_SEL at (120,180), 180° on a 140×200 mm board yields approx. 725.1 mm, a 17.6% reduction.
- For both, pin-to-slot pair mapping must be reversed across the 2×4 header to preserve left-to-right slot order and align SIM_A/SIM_B row order: Slot1→pins7/8, Slot2→5/6, Slot3→3/4, Slot4→1/2.
- This is a study option only. It changes the currently documented pin-to-slot mapping and is not approved. Do not edit PCB/netlist/harness pinout until user approval.
- 185 mm gives approx. 5 mm nominal rear-edge margin around the header footprint; 200 mm gives approx. 15 mm. Cable/mating connector clearance and H4 hardware still need checking.
- A plausible non-crossing output order exists, but shared power, ground and CAB_INPUT routes may occupy the same escape corridors. No full route proof exists.

No PCB geometry, nets or pin mapping changed. No KiCad DRC, 3D Viewer or physical connector test was run.


## 16. Corrected split-socket architecture and placement study R0.2 — 2026-12-08

User clarified the intended architecture:
- There is **one physical external 1P8T selector**.
- MAINBOARD has **two separate four-signal sockets** feeding that one selector.
- Socket A carries Slot 1 A/B and Slot 2 A/B outputs.
- Socket B carries Slot 3 A/B and Slot 4 A/B outputs.
- This is not a two-selector architecture.
- External selector pin order is unrestricted and may be chosen to suit the PCB routing.

New report:
`MAINBOARD_SPLIT_SELECTOR_SOCKET_PLACEMENT_STUDY_R0.2_2026-12-08.md`
Commit: `2d17d93ebe89ee938356eb76cea50196187026de`.

Candidate 2×2, 2.54 mm pitch four-signal socket centers:
- Socket A: (39.82,175.00) mm, serving slots 1+2.
- Socket B: (93.02,175.00) mm, serving slots 3+4.
- SIM_A and SIM_B occupy separate rows; adjacent slots occupy left/right columns.
- This pin assignment preserves left-to-right ordering and requires no output-net crossings at the endpoint level.

Calculated Manhattan lower bounds from actual R0.4 source pads:
- Two local 2×2 sockets: 352.72 mm total.
- One central 2×4 header at (66.42,175): 448.96 mm.
- Two local sockets reduce the endpoint lower bound by 96.24 mm (about 21.4%) versus one central 2×4 header.
- Previous far-right 2×4 header at (120,175): 685.12 mm; split sockets reduce that lower bound by 332.40 mm (about 48.5%).
- Alternative groupings (1+3 / 2+4 and 1+4 / 2+3) each yield 459.12 mm, so adjacent grouping (1+2 / 3+4) is preferred.

These are Manhattan endpoint lower bounds, not actual routed lengths or proof of 1.00/1.00 mm route feasibility. A/B convergence, lateral escape from 805 pad rows, and power/ground/CAB_INPUT routing still need coordinate-level design.

Mechanical caveats:
- 2×2 connector format is a provisional geometric model; exact connector family and mating harness are not yet selected.
- Centers at Y=175 have a tight rear-edge margin on a 140×185 mm board; 140×200 mm is more forgiving, subject to the actual connector and cable envelope.
- The connectors lie in inter-card corridors; CAB-card components, solder tails, mating plug and cable bend must be checked in 3D before acceptance.

No PCB footprint, track, net assignment, outline or mounting hole was changed. No complete 1.00/1.00 mm route has been demonstrated. No KiCad DRC, 3D Viewer, connector mating-envelope check or physical toner-transfer test was run.

Next: construct explicit eight-output pad fanouts for the two local sockets, then route +12V, -12V, PWR_0V, CAB_INPUT and AGND around the same corridors under the mandatory 1.00 mm track / 1.00 mm edge-gap rules. Preserve R0.4 unchanged as the electrical baseline.


## 17. User-approved connector-count flexibility and four-local-pair option — 2026-12-08

User clarified that the connector grouping is fully flexible. Acceptable candidates include:
- one 8-signal connector group;
- two 4-signal connector groups;
- four 2-signal connector groups (one local pair per CAB card);
- other practical connector counts/pin arrangements if they improve routing and assembly.

There remains **exactly one external physical 1P8T selector**. Multiple MAINBOARD connectors are merely cable interfaces feeding that one selector; they are not multiple selector switches.

The eight simulation output nets must remain isolated from one another. Each of the eight conductors reaches a separate selector throw. The selector common `CAB_SELECTED` is a separate ninth conductor to MAINBOARD 2.

New connector grouping study:
`cabinet-simulators/pcb/MAINBOARD_SELECTOR_HARNESS_CONNECTOR_OPTIONS_R0.1_2026-12-08.md`
Latest report correction commit: `63e1de957a883126292ead5ade74cdcd8a25ef4e`.

Geometry-only candidate results:
- Four 2-pin connector concept, one local A/B pair per slot, hypothetical centers X≈37.0, 63.8, 90.0, 117.0 mm and pad rows Y=162.73/165.27 mm: summed endpoint Manhattan lower bound ≈253.1 mm.
- One hypothetical centered 2×4 connector at (75,175), pad columns X=71.19, 73.73, 76.27, 78.81 and rows Y=173.73/176.27, with slot pairs mapped in increasing X order: summed endpoint Manhattan lower bound ≈361.0 mm.
- Two 4-output connectors remain a candidate, but need exact connector footprints/endpoints before a directly comparable lower-bound calculation.
- The previous two-connector candidate at centers (39.82,175) and (93.02,175) belongs to the separately documented split-socket placement study; its 352.72 mm lower bound is retained as a distinct explicit geometry option.

Interpretation:
- Four local 2-pin connectors give the shortest endpoint geometry so far, but their inter-card locations may conflict with future CAB-card components, leads, solder joints, plug bodies or card extraction.
- Two 4-signal connectors are a strong compromise: fewer physical plugs than four local connectors while avoiding one dense 8-signal convergence point.
- One 8-signal connector is simplest as a single harness interface but has the highest local routing density.
- The endpoint figures are Manhattan lower bounds only. They are not routed lengths, not proof of single-layer feasibility, and not a KiCad DRC result.

Next:
1. Compare exact THT 2-pin, 4-pin and 8-pin connector families, including pad pitch, body, mating plug and cable exit.
2. Place the alternatives against the actual 3D card planes, component bodies, solder tails and insertion/removal envelope.
3. Recalculate the two 4-signal connector arrangement using exact footprints.
4. Construct lateral escapes from the 805 output pads, then route all eight outputs together with +12V, -12V, PWR_0V, CAB_INPUT and AGND at minimum 1.00 mm track width and 1.00 mm copper-edge clearance.
5. Do not alter the production PCB, net map or selector harness pinout until an exact connector arrangement and complete legal route are demonstrated.

No PCB geometry, nets, outline or pin assignments were changed. No connector family was selected. No complete 1.00/1.00 mm route was demonstrated. KiCad DRC, 3D Viewer and physical connector/etch tests remain unperformed.


## 18. Wider-pitch split-socket refinement — 2026-12-08

The previous two-socket placement study used a provisional 2.54 mm pitch / 1.7 mm pad model. Its adjacent pad copper gap is only 0.84 mm, so it is not the preferred model where connector choice is still flexible.

New addendum in:
`MAINBOARD_SPLIT_SELECTOR_SOCKET_PLACEMENT_STUDY_R0.2_2026-12-08.md`
Commit: `e9109811f0ba9aeff4a13dc4b3bf020cd547de2c`.

Preferred geometry model for continued study:
- Two 2×2 connectors, one serving Slots 1+2 and the other Slots 3+4.
- 3.96 mm pitch in both axes.
- Assumed 2.20 mm THT pad size gives 1.76 mm pad-to-pad copper edge gap.
- Socket centers remain (39.82,175.00) and (93.02,175.00) mm.
- Resulting summed output endpoint Manhattan lower bound: **347.04 mm**.
- This remains a lower bound only; not a routed-length prediction or proof of track-to-pad clearance.

A 5.08 mm-pitch locking connector may also be compared if its body and mating plug fit. The 2.54 mm-pitch 1.7 mm pad model is retained as a historical comparison but is no longer the preferred geometry.

No PCB footprint, track, net, outline or harness assignment was changed. No complete 1.00/1.00 mm route, KiCad DRC, 3D Viewer or physical fit test was run.


## 17. Real split-socket connector and output fanout obstruction review R0.1 — 2026-12-08

New report:
`MAINBOARD_SPLIT_SOCKET_CONNECTOR_AND_FANOUT_REVIEW_R0.1_2026-12-08.md`
Commit: `0a88cd83c40b8378ee5725566e5332d6652054f1`.

Real connector family identified:
- PCB header: **Amphenol FCI 75869-130LF**, 4-position 2×2, 2.54 mm pitch, vertical shrouded THT.
- Mating cable receptacle: **Amphenol FCI 71600-104LF**, 4-position 2×2 IDC.
- 4-position receptacle is without strain relief; cable restraint needs consideration.
- Header body approx.12.29×9.55 mm, height9.57 mm; receptacle housing height10.60 mm.
- Exact connector and mating harness are candidates only; no footprint added yet.

Mechanical study:
- 805 connector body envelopes in adjacent slots leave a nominal 17.90 mm X corridor.
- Rotating the 2×2 header 90° puts its 9.55 mm body dimension across X.
- Candidate center X=37.82 mm between Slots 1/2 leaves approx.4.695 mm to Slot 1 connector body and3.655 mm to Slot 2 body.
- Symmetric Socket B center X=91.02 mm between Slots 3/4.
- Candidate Y=150 gives body Y≈143.855…156.145; Y=175 gives Y≈168.855…181.145.
- Y=150 can fit the 170 mm outline in XY, but the header body overlaps the 805 connector body envelope in Y and needs exact 3D/mated-plug review.
- Y=175 clears the 805 connector bodies in Y; 140×200 provides much more rear-edge margin than 140×185.

Critical routing findings:
- Opposite-row unconnected 805 pads are physical copper/drill obstacles, not empty space.
- Direct Slot 2 SIM_A route from (53.12,138.98) to the left-column socket pad (41.09,173.73) passes within about0.876 mm center-to-center of the opposite-row pad at (48.08,150.86), so it is invalid.
- The mirrored problem affects Slot 4.
- Direct straight SIM_A/SIM_B traces to a socket at Y=175 have minimum centerline spacing about0.963 mm, which fails the required 2.00 mm minimum centerline spacing for 1.00 mm tracks with 1.00 mm edge gap.
- Direct routes at Y=155 have only about2.004 mm minimum centerline spacing (no useful margin); at Y=150 about2.387 mm, but mechanical overlap and opposite-row pad obstructions remain unresolved.

No PCB footprint, track, net assignment, outline or mounting hole was changed. No complete 1.00/1.00 mm route has been demonstrated. No KiCad DRC, 3D Viewer, connector mating-envelope test or physical toner-transfer test was run.

Next: route Slot 1/3 outputs toward local sockets and Slot 2/4 outputs around the far/rear end of their 805 connector bodies, then check all five shared supply/input/ground nets in the same corridors. Compare rotated header positions Y=150 and Y=175 with the actual mated receptacle and cable envelope. Keep the 140×170/185/200 outline decision open until route and mechanical checks are complete.


## 18. Rotated 2×2 socket in inter-slot corridor study R0.1 — 2026-12-08

New report:
`MAINBOARD_ROTATED_2X2_SOCKET_IN_GAP_PLACEMENT_STUDY_R0.1_2026-12-08.md`
Commit: `0e6c2c93b61b9157c883b08140f16ce227549b31`.

The real Amphenol FCI 75869-130LF 2×2 header was evaluated rotated 90° in the gap between adjacent 805 connector bodies:
- Slot 1/2 body-to-body X gap: 17.90 mm.
- Candidate Socket A center: (37.82,145.00) mm.
- Candidate Socket B center: (91.02,145.00) mm.
- Rotated header body envelope at Socket A: X=33.045…42.595, Y=138.855…151.145 mm.
- Nominal body clearance to Slot 1 805: 4.695 mm; to Slot 2 805: 3.655 mm.
- Symmetric for Socket B between Slots 3/4.
- This is a plausible XY body fit, but the mating receptacle/cable, insertion sweep and hand-soldering access remain unverified in 3D.

Direct Slot 1/3 fanout to the local socket:
- Candidate source-to-pad routes have 2.54 mm minimum centerline separation.
- With 1.00 mm traces, nominal track-to-track edge gap is 1.54 mm.
- Static clearance to other same-row 805 square pads is approx.1.61 mm minimum for SIM_A and2.29 mm for SIM_B.
- Symmetric result for Slot 3 to Socket B.

Critical limitation:
- Slot 2/4 outputs cannot directly route leftward to the local socket because they pass through the opposite-row 805 pads.
- Slot 2 SIM_A direct path from (53.12,138.98) to (39.09,143.73) passes within about0.876 mm center-to-center of the opposite-row pad at (48.08,150.86), a definite collision.
- Slot 2/4 must bypass the rear end of their 805 connector bodies (nominal body ends Y≈163.5 mm) before returning to the local socket.
- The 140×170 outline leaves only about6.5 mm beyond that nominal rear body edge; 185/200 mm options provide more bypass margin.

Comparison:
- Rear socket Y=175 clears the 805 bodies in Y but direct A/B traces have only about0.963 mm minimum centerline spacing, failing the required2.00 mm centerline spacing for 1.00 mm tracks and1.00 mm gap.
- Y=145 rotated sockets improve direct Slot 1/3 routing and fit the inter-slot body corridor, but Slot 2/4 bypass remains unresolved.

No PCB footprint, track, net assignment, outline or mounting hole changed. No complete 1.00/1.00 mm route has been demonstrated. No KiCad DRC, 3D Viewer, connector mating-envelope test or physical toner-transfer test was run.

Next: construct explicit non-crossing rear-bypass routes for Slot 2 and Slot 4, then check all five shared nets (+12V, -12V, PWR_0V, CAB_INPUT, AGND) against the same geometry. Preserve 1.00 mm minimum track width and 1.00 mm track-to-track edge gap.


## 19. Latest user-confirmed toner-transfer and card-edge height requirements — 2026-12-08

The user's latest instruction confirms the existing conservative toner-transfer baseline and makes the card-edge height criterion explicit for the MAINBOARD redesign.

### 19.1 Copper geometry
- F.Cu track width must be at least **1.00 mm**.
- Edge-to-edge spacing between separate tracks must be at least **1.00 mm**.
- Prefer wider tracks and larger gaps where space allows. Avoid narrow neck-downs, slivers, acute corners and marginally separated long runs.
- Design for toner-transfer imperfections and lateral undercut. Longer etching may clear residual copper bridges but also erodes exposed trace edges; do not rely on etch duration to rescue narrow geometry.
- Apply 1.00 mm copper separation to track-to-track geometry. Apply it to track-to-pad/pad-to-pad wherever fixed THT geometry permits. Do not thread tracks between close 805 pads; escape laterally and respect every physical pad, including unconnected opposite-row pads.
- Keep F.Cu-only construction. No B.Cu, vias, wire jumpers, topology changes or unapproved substitutions.

### 19.2 Card-edge component height
- Under each vertical CAB-card edge/insertion path, MAINBOARD components must be **no higher than 16.0 mm** above the MAINBOARD surface.
- The limit applies to the complete physical envelope: body, leads, solder tails, connector housing, mating plug and assembly tolerance.
- This is a local keep-out along the four front-to-back card paths, not a blanket 16 mm limit over the whole MAINBOARD.
- A component at or below 16 mm may remain only if its body and protrusions do not enter the actual card insertion/removal sweep.
- The known 19.6 mm C5/C6 film capacitors remain relocation candidates where their bodies intersect the card path. Do not accept the previous C5/C6 trial positions until the four affected nets are rerouted under the 1.00/1.00 mm rules.
- Do not move low-profile components just because their 2D footprints overlap the card-plane projection.

### 19.3 Current selector connector study remains the more recent reference
- Exactly one physical external 1P8T selector is used.
- MAINBOARD has two separate four-signal sockets, each carrying a pair of adjacent slots, and both harnesses go to that one selector.
- The current real-part candidate is Amphenol FCI 75869-130LF (2×2, 2.54 mm pitch, THT) with 71600-104LF mating receptacle. It is not yet placed or approved; cable exit, restraint and full 3D mating envelope remain open.
- The rotated inter-slot socket candidate at centers (37.82,145.00) and (91.02,145.00) mm gives promising direct Slot 1/3 fanout, but Slot 2/4 must bypass the rear ends of the 805 bodies. That bypass and all shared rails remain unrouted.
- Do not revert to the older 3.96 mm / 2.20 mm connector geometry as if it were the selected real connector.

### 19.4 PCB release gate
- Source R0.4 remains unchanged at blob SHA f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5.
- Existing R0.4 routing is unsuitable: 755 of 763 F.Cu segments are 0.20 mm wide. A global width inflation is not acceptable; the complete route graph needs redesign.
- No new fabrication PCB is released by this restore update. A candidate must include complete single-sided connectivity, 1.00 mm minimum width, 1.00 mm track-to-track gap, documented fixed-pad exceptions, the 16 mm card-edge height audit, and actual KiCad DRC/3D checks.
- If these conditions cannot be met, report the exact obstructed nets/regions. Do not reduce the rules or add jumpers/vias silently.


## 20. C5/C6 low-profile lying-flat recheck R0.2 — 2026-12-08

New report:
`MAINBOARD_TONER_TRANSFER_AND_CARD_EDGE_CLEARANCE_SPEC_R0.1_2026-12-08.md`
`C5_C6_LOW_PROFILE_LYING_FLAT_RECHECK_R0.2_2026-12-08.md`

The lying-flat option previously considered for C5/C6 has been rechecked against the now-mandatory 1.00 mm F.Cu track width and 1.00 mm track-to-track edge gap.

Candidate geometry:
- C5 center (35.6,64.0), 90°.
- C6 center (35.6,92.0), 90°.
- Body lies on its 11.5 mm side, nominal height about 11.5 mm.
- Body XY extents C5 X=25.8…45.4, Y=53…75; C6 X=25.8…45.4, Y=81…103.
- Approximate pad centers: C5 (35.6,54)/(35.6,74); C6 (35.6,82)/(35.6,102), preserving nets 12/13 and 7/8 respectively.

Bare card-facing surface clearance is nominally 1.0 mm to Slot 1 and 4.4 mm to Slot 2. The 1.0 mm side is tight; CAB-card component bodies, leads, solder and insertion tolerances still need a full envelope check.

A 1.00 mm-wide PWR_0V trace at X=38.4983 relative to the proposed pad centerline X=35.6 leaves a calculated pad-to-track copper gap of 1.1983 mm (only 0.1983 mm margin over the 1.00 mm target). This is a local static result, not a complete routing or DRC pass.

All four nets (12 LINE_HOT, 13 LINE_HOT_AC, 7 LINE_COLD, 8 LINE_COLD_AC) remain unrouted for this candidate. R0.4 has 755/763 F.Cu segments at 0.20 mm and cannot be made compliant by global width inflation. The lying-flat placement remains a mechanical candidate only.

The option of mounting C5/C6 on the underside of MAINBOARD is distinct from lying them flat on the top side. It remains unassessed pending the enclosure-floor/standoff Z-stack, underside lead/solder envelope and service access. Bottom-side component mounting does not authorize B.Cu routing.

No PCB footprint, track, net, outline or mounting hole was changed. No fabrication-ready PCB is released. R0.4 remains the unchanged rollback source.

Next: validate the facing CAB-card component envelopes; then construct and check all four C5/C6 routes against 1.00/1.00 mm constraints and all existing rails/pads. If infeasible, report exact obstructions rather than weakening the rules or changing topology.
