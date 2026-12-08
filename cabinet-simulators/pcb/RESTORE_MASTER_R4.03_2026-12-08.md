# RESTORE MASTER R4.03 — 2026-12-08 — MAINBOARD support points candidate

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Previous restore master: R4.02
Current scope: MAINBOARD mechanical support-point candidate; no electrical redesign.

## 1. User-confirmed CAB card / rack working envelope

- Current working CAB-card size for mechanical sizing: **50 mm vertical height × 200 mm front-to-back depth**.
- This replaces the earlier 58 × 175 mm working envelope for further mechanical calculations.
- A 250–300 mm deep rack is acceptable as a procurement range; exact chassis model and internal dimensions are not yet selected.
- Do not reopen the already clarified card-height/orientation question.
- Do not modify the existing CAB or MAINBOARD connector/footprint geometry as part of this mounting-support task.

## 2. MAINBOARD baseline

- Correct repository: `miloszcichecki/Cucumber---peeling`.
- Branch: `cab-fender-twin-bassman`.
- Electrical baseline file: `cabinet-simulators/pcb/MAINBOARD_4SLOT_PLACEMENT_R0.3.kicad_pcb`.
- Baseline board outline: 140 × 170 mm.
- Laminate thickness: 1.6 mm.
- Four 805 placeholder socket centres:
  - J_SLOT1 (24.0,137.0)
  - J_SLOT2 (50.6,137.0)
  - J_SLOT3 (77.2,137.0)
  - J_SLOT4 (103.8,137.0)
- Baseline contains 763 F.Cu track segments, no vias and no copper zones.

## 3. New mounting candidate

File:
`cabinet-simulators/pcb/MAINBOARD_4SLOT_MOUNTING_CANDIDATE_R0.4.kicad_pcb`

Four candidate NPTH support holes were added to a separate copy of the electrical baseline:

| Ref | X | Y | Role |
|---|---:|---:|---|
| H1 | 18.0 mm | 4.0 mm | Front-left |
| H2 | 120.0 mm | 4.0 mm | Front-right |
| H3 | 7.0 mm | 145.0 mm | Rear-left, near slot bank |
| H4 | 117.0 mm | 145.0 mm | Rear-right, near slot bank |

- H3/H4 are 8 mm behind the slot centreline at Y=137 mm.
- H3/H4 flank the outer ends of the four-slot bank; this is intended to reduce MAINBOARD bending during card insertion and removal.
- H1 is shifted inward to clear the J_PWR footprint/body.
- Hole size: 3.2 mm NPTH, M3 clearance candidate.
- Preliminary spacer/washer envelope: 6 mm maximum outside diameter.
- Reference labels are on Cmts.User, not production silkscreen.
- Existing nets, pads, component positions, tracks and Edge.Cuts were not intentionally changed.

## 4. Static copper/component clearance results

Measured from the original R0.3 board:
- H1: nearest F.Cu track edge 5.981 mm from centre; nearest pad edge 6.356 mm; nearest footprint body edge 4.0 mm (J_PWR).
- H2: nearest track edge 32.427 mm; nearest pad edge 31.002 mm; nearest body edge 74.988 mm.
- H3: nearest track edge 6.924 mm; nearest pad edge 13.048 mm; nearest body edge 12.65 mm (J_SLOT1).
- H4: nearest track edge 9.846 mm; nearest pad edge 9.292 mm; nearest body edge 8.85 mm (J_SLOT4).

After subtracting the 1.6 mm hole radius, minimum hole-to-track clearance is 4.38 mm (H1); minimum hole-to-pad clearance is 4.76 mm (H1). With a 6 mm hardware envelope, minimum remaining copper gap is about 2.98 mm (H1). The four holes are geometrically clear of the existing tracks and pads in this static review.

Board-edge distances from hole centres: H1/H2 4 mm; H3 7 mm; H4 23 mm. For a 6 mm OD spacer, remaining edge margins are 1 mm, 1 mm, 4 mm and 20 mm respectively.

These are static geometry checks, not a KiCad DRC or physical assembly pass. The actual screw head, washer, standoff, connector housing, solder-tail and tool-access envelopes must still be confirmed.

## 5. Verification status

- Candidate board syntax/parenthesis balance: checked.
- Candidate board: 38 footprints, 763 track segments, exactly 4 NPTH holes.
- Original electrical baseline retained as a separate file.
- KiCad DRC: **not run**.
- Physical chassis fit: **not verified**.
- Mounting hardware selection: **provisional**.
- Four support-point coordinates: **candidate placed, not fabrication released**.

## 6. Required next steps

1. Confirm actual M3 hardware or revise hole diameter/clearances to the selected fastener.
2. Select the 250–300 mm rack and obtain its internal floor, width, depth and mounting datums.
3. Check bottom-side THT solder protrusions and tool access at H1…H4.
4. Open candidate in KiCad 9 and run full DRC; inspect NPTH drill output and 1:1 print.
5. Check the complete 50 × 200 mm CAB-card insertion/removal envelope and the top retaining bar/cover stack in the actual chassis.
6. Only after these checks, promote the candidate to the production MAINBOARD file.

## 7. Release disposition

- Electrical design: unchanged from R0.3.
- Mechanical support pattern: four-point candidate in R0.4.
- Fabrication release: **NOT AUTHORIZED** pending DRC, hardware and chassis verification.


## 8. Full-depth CAB card insertion clearance audit (added 2026-12-08)

Audit file:
`cabinet-simulators/pcb/MAINBOARD_CARD_INSERTION_CLEARANCE_AUDIT_R0.1_2026-12-08.md`

Source candidate PCB:
`cabinet-simulators/pcb/MAINBOARD_4SLOT_MOUNTING_CANDIDATE_R0.4.kicad_pcb`
SHA: `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`

Assumed card plane: 200 mm long edge centred at slot datum Y=137 mm, giving Y=37…237 mm. The part overlapping the 170 mm MAINBOARD is Y=37…170 mm.

**Result: mechanical insertion clearance FAIL.** Current component placement intersects several upright card planes:
- J_SLOT1: C5 and C6 body outlines cross X=24.0 mm.
- J_SLOT2: R4 and R5 body outlines cross X=50.6 mm.
- J_SLOT3: JP_PAD body outline crosses X=77.2 mm.
- J_SLOT4: C7 body outline ends at X=103.5 mm, only 0.3 mm from X=103.8 mm card plane; its pad lies on the nominal plane coordinate.

Additional near-clearance items: J_SLOT1 R1/U6/C2; J_SLOT2 R2/R3 pads; J_SLOT3 R8/C8; J_SLOT4 C7 pad.

No PCB geometry, routing, component placement, connector placement or mounting-hole position was changed by the audit. The board cannot be considered mechanically compatible with four fully inserted cards until these conflicts are resolved. No KiCad DRC or 3D collision simulation was run.

The audit assumes the 200 mm card edge is centred on Y=137 mm. All definite conflicts are within Y=62…106 mm, so a modest longitudinal datum shift does not remove them.


## 9. Card insertion relocation feasibility study (added 2026-12-08)

Study: `cabinet-simulators/pcb/MAINBOARD_CARD_INSERTION_RELOCATION_STUDY_R0.1_2026-12-08.md`
Source remains unchanged: `MAINBOARD_4SLOT_MOUNTING_CANDIDATE_R0.4.kicad_pcb`, SHA `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`.

Placement-level conclusion: **a no-lift solution appears geometrically plausible** using 90° rotations of C5/C6 and R4/R5 plus small shifts of JP_PAD, C7, R1, U6, R2/R3, R8 and C8. Trial coordinates and rationale are in the study. These are not committed PCB moves; affected nets must be rerouted and all clearances rechecked before accepting a new board.

Alternative card lift if C5/C6 are retained in place: approximately 19.6 mm to clear the capacitor body, or about **20.6 mm including 1 mm assembly allowance**. This is a substantial increase and would require a longer card insertion tongue / reduced connector engagement unless the connector arrangement is changed. The estimate is provisional pending actual component and 805 connector models.

No PCB footprints/tracks were changed. R0.4 remains the rollback point. No KiCad DRC, 3D collision simulation or physical test was run.


## 10. 805 card tongue / vertical clearance calculation (added 2026-12-08)

Calculation record:
`cabinet-simulators/pcb/CAB_CARD_805_TONGUE_LIFT_CALC_R0.1_2026-12-08.md`

Using the user's working assumptions:
- 805 connector usable insertion height assumed: 16.0 mm.
- Existing tongue extension/overtravel: 2.0 mm.
- Current tongue projection: 18.0 mm total.
- Card PCB lower edge therefore sits nominally 18.0 mm above MAINBOARD.
- C5/C6 body height: 19.6 mm; desired air gap: 1.0 mm.
- Required card lower-edge height to clear C5/C6: 20.6 mm.
- Additional card rise relative to current position: **2.6 mm**.
- To retain full connector engagement, tongue projection would need to increase from 18.0 to **20.6 mm total** (additional 2.6 mm beyond the existing tongue).

This is conditional on 16 mm being usable insertion depth, not merely the outside housing height. The delivered HONGQIWEI 805 connector must be checked before fabrication. Do not change the connector footprint based on this estimate alone.

No PCB geometry changed in this calculation. R0.4 remains the unchanged rollback candidate. No KiCad DRC, 3D collision simulation or physical test was run.


## 11. Corrected vertical card-clearance recheck (added 2026-12-08)

Report:
`cabinet-simulators/pcb/MAINBOARD_VERTICAL_CLEARANCE_RECHECK_R0.2_2026-12-08.md`

The card lower edge is now treated as 18.0 mm above MAINBOARD (16.0 mm connector insertion datum + 2.0 mm existing tongue overtravel). Components up to 16.0 mm high therefore have about 2.0 mm nominal vertical clearance and do not need to be moved just because their footprint crosses the card's XY projection.

**Only C5 and C6 are confirmed mandatory relocation candidates** under this height criterion: both MPEM film capacitors have 19.6 mm bodies and currently cross the J_SLOT1 card plane. R4/R5, JP_PAD, C7, R1/U6/R2/R3/R8/C8 and other low-profile items should remain in place unless a separate PCB-to-PCB placement or solder-access issue is demonstrated.

Trial placement for C5/C6 only: rotate 90° and move to C5 (35.5,63.0), C6 (35.5,91.0). Their resulting XY body envelopes clear the four card planes. These trial moves have **not** been applied to the PCB because their four affected F.Cu nets need rerouting; direct straight-line routes cross existing vertical -12V / PWR_0V tracks. No tracks were modified. R0.4 remains the unchanged rollback candidate.

No KiCad DRC, 3D collision simulation or physical test was run.
