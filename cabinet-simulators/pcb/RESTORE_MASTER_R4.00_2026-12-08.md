# RESTORE MASTER R4.00 — 2026-12-08 — retainer interface CAD coupon

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Previous restore master: R3.99
Previous commit: `f68ea17d5c1111e0ce2639ed1af13a4da3415200`

## 1. Binding project geometry

- CAB-FENDER daughtercard outline: 58 × 175 mm, unchanged.
- Installed orientation in project baseline: 58 mm vertical and 175 mm front-to-back.
- MAINBOARD: 140 × 170 mm candidate, 1.6 mm PCB.
- Four 805 placeholder socket centres: (24.0,137.0), (50.6,137.0), (77.2,137.0), (103.8,137.0) mm.
- Slot pitch: 26.6 mm; first-to-fourth centre span: 79.8 mm.
- MAINBOARD R0.3 electrical DRC: 0 violations, 0 unconnected pads, 0 footprint errors. This is not a mechanical fit pass.
- MAINBOARD has zero NPTH mounting holes; no chassis mounting coordinates have been released.

## 2. User-approved retainer concept

- One common aluminium flat bar/comb across the full internal rack width.
- Bar cross-section: 5 mm thick × approximately 30 mm wide.
- Bar includes notches aligned with all four card planes.
- Notches restrain lateral rocking and prevent cards lifting out of the card-edge sockets.
- Nominal clearance between bar top and inside top cover: 10 mm.
- Full bar length is to be measured between its chassis end supports; do not assume 482.6 mm front-panel width is the internal span.

Working CAD orientation for the first interface coupon: 5 mm dimension vertical Z, 30 mm dimension front-to-back Y, bar length along rack-width X. Confirm this physical orientation before cutting the production bar.

## 3. New CAD files

- `cabinet-simulators/pcb/NOTCHED_RETAINER_4SLOT_INTERFACE_GAUGE_R0.1.scad`
  - Editable OpenSCAD source for a 100 × 30 × 5 mm four-notch test coupon.
  - Four notch centres at 26.6 mm pitch; derived local positions 10.1, 36.7, 63.3, 89.9 mm.
  - Prototype notch width 2.0 mm: 1.6 mm nominal card thickness + 0.4 mm total clearance.
  - Prototype notch engagement depth 15 mm into the 30 mm width.
- `cabinet-simulators/pcb/NOTCHED_RETAINER_4SLOT_INTERFACE_GAUGE_R0.1.md`
  - Explains derived dimensions, provisional dimensions and release limits.

The coupon is an interface gauge only. Its 100 mm length and 10.1 mm margins are not the full rack bar's dimensions. The 2.0 mm notch width and 15 mm engagement depth are prototype values, not approved manufacturing tolerances.

## 4. 2U vertical stack

- Standard 2U external height: 88.9 mm.
- Assumed top/bottom sheet thickness: 1.2 mm each; estimated clear height 86.5 mm (range 85.9–86.9 mm).
- 58 mm card + 5 mm bar thickness in Z + 10 mm cover gap = 73 mm.
- Remainder below socket seating datum: nominal 13.5 mm (range 12.9–13.9 mm).
- 805 socket vertical projection remains unverified; its seller listing envelope does not establish orientation or seating datum.
- MAINBOARD support height and hole coordinates remain OPEN.

## 5. Mechanical validation status

Completed:
- Confirmed MAINBOARD R0.3 outline and 1.6 mm thickness from the actual KiCad board.
- Confirmed four socket centres and 26.6 mm pitch from the placement report.
- Confirmed current MAINBOARD DRC report: 0 violations, 0 unconnected pads, 0 footprint errors.
- Confirmed no NPTH mounting holes / empty NPTH drill export.
- Created editable retainer slot-pitch interface coupon and documented all assumptions.

Not completed:
- OpenSCAD render / mesh export or KiCad 3D assembly.
- Physical card fit against 2.0 mm prototype notches.
- Full-width bar length, absolute slot offset, end brackets and fasteners.
- Actual 805 connector seating height and body/tail keepout.
- Actual chassis inner width, floor datum, cover returns and local clearances.
- MAINBOARD support/bracket geometry and mounting holes.
- Full card insertion/removal swept-volume check.
- Full 2U mechanical fit pass.

## 6. Next work

1. Validate the four-notch gauge against a real 1.6 mm daughtercard edge; adjust notch width/depth if required.
2. Establish the exact position of the bar in chassis Y and the absolute first-slot offset from the rack side datum.
3. Dimension end supports and full bar length from the actual chassis internal span.
4. Measure the 805 connector vertical projection and establish socket seating datum.
5. Solve MAINBOARD low-profile supports within the 12.9–13.9 mm nominal lower stack budget.
6. Only after collision review, add NPTH mounting holes and regenerate exports.
7. Perform coordinated assembly and extraction checks.

## 7. Release disposition

- Card outline and four-slot pitch: **PRESERVED**.
- Retainer architecture: **CONFIRMED**.
- Four-slot interface coupon: **CAD SOURCE ADDED; PROTOTYPE ONLY**.
- Full rack-width retainer: **NOT RELEASED**.
- MAINBOARD chassis mounting holes: **NOT ADDED**.
- Complete 2U mechanical assembly: **NOT PASSED**.
- Fabrication release: **NOT AUTHORIZED**.
