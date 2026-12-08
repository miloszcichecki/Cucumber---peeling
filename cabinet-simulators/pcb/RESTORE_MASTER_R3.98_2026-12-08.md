# RESTORE MASTER R3.98 — 2026-12-08 — 2U stack-up envelope

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Previous restore master: R3.97
Previous checkpoint commit: `639fc60e708fd7c2435b8c862169adcc0ceb1dae`
This checkpoint includes provisional 2U stack-up study commit `43e12f098ecd9c374e87efc565c985d6a40e8975`.

## 1. User-directed mechanical assumptions

- Standard 2U external rack height: 88.9 mm.
- Chassis top and bottom sheet assumed 1.2 mm each for the first pass; sensitivity checked from 1.0 to 1.5 mm each.
- CAB-FENDER card remains 58 mm vertical × 175 mm front-to-back.
- Common aluminium retainer bar: 5 mm vertical envelope.
- Nominal clearance from retainer top to inside of cover: 10 mm.
- MAINBOARD horizontal; daughtercards vertical, inserted from above.

## 2. Calculated vertical envelope

Estimated clear internal height:
- 86.9 mm with 1.0 mm top/bottom sheet,
- 86.5 mm nominal with 1.2 mm sheet,
- 85.9 mm with 1.5 mm sheet.

Card + retainer + cover gap = 58 + 5 + 10 = **73 mm**.

Remaining from the socket card-seating datum down to the inside chassis floor:
- 13.9 mm (1.0 mm sheet),
- **13.5 mm nominal** (1.2 mm sheet),
- 12.9 mm (1.5 mm sheet).

This remaining height must include socket vertical projection, MAINBOARD PCB thickness (1.6 mm), support/standoff height, fastener and tolerances.

## 3. Critical open issue

The 805 socket listing gives overall dimensions approximately 53 × 8.7 × 16.3 mm but does not identify a controlled vertical datum. If 8.7 mm were the vertical projection, only 1.6 mm would remain nominally after the socket and PCB, before any standoff/tolerance. If 16.3 mm were vertical, the stack would already exceed the nominal budget before PCB or supports. These are bounding examples only; actual connector orientation/projection must be measured.

Therefore no conventional standoff height or MAINBOARD mounting-hole coordinates are frozen. Low-profile support or formed side brackets may need evaluation. No holes/copper/geometry were changed.

## 4. Preserved baseline

- Daughtercard outline/orientation: 58 mm vertical × 175 mm front-to-back.
- MAINBOARD R0.3 candidate outline: 140 × 170 mm, thickness 1.6 mm.
- Four slot centres remain X=24.0, 50.6, 77.2, 103.8 mm at Y=137.0 mm.
- MAINBOARD still has zero NPTH mounting holes and empty NPTH drill export.
- Electrical R0.3 DRC report remains 0 violations, 0 unconnected pads, 0 footprint errors; this is not a mechanical pass.
- 805 socket is still placeholder; actual body orientation, tail geometry, seating datum and mounting holes remain unverified.

## 5. New file

`cabinet-simulators/pcb/2U_VERTICAL_STACKUP_AND_MAINBOARD_MOUNTING_ENVELOPE_R0.1.md`

Contains the 2U stack calculation, retainer-bar envelope, conditional connector-height cases, and required measurements.

## 6. Mechanical release status

- 2U nominal vertical envelope: **calculated provisionally**.
- 5 mm retainer and 10 mm cover gap: **assumed as directed**.
- Connector vertical projection: **OPEN — critical**.
- MAINBOARD mounting supports/holes: **OPEN — not added**.
- Actual chassis floor datum and internal features: **OPEN**.
- Retainer fixing and card contact geometry: **OPEN**.
- Full insertion/removal collision check: **OPEN**.
- Fabrication release: **NOT AUTHORIZED**.

Next: use the actual 805 connector sample/drawing to determine the vertical socket projection, then solve the low-profile MAINBOARD support arrangement and derive mount coordinates from the chassis floor datum. Preserve the 58 × 175 mm card geometry.
