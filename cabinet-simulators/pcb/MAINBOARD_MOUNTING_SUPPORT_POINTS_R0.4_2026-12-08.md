# MAINBOARD mounting/support points R0.4 — 2026-12-08

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Electrical baseline inspected: `MAINBOARD_4SLOT_PLACEMENT_R0.3.kicad_pcb`
Baseline blob: `7fd00ce3453a27b8488d4e502498e14d263bb23a`
Candidate PCB: `MAINBOARD_4SLOT_MOUNTING_CANDIDATE_R0.4.kicad_pcb`

Status: **four NPTH support holes added to a separate candidate PCB; chassis/hardware fit and KiCad DRC still pending.**

## 1. Board and slot geometry confirmed

- MAINBOARD outline: 140 × 170 mm, coordinates X=0…140 and Y=0…170.
- Laminate thickness: 1.6 mm.
- Four 805 socket placeholder centres:
  - J_SLOT1: (24.0, 137.0)
  - J_SLOT2: (50.6, 137.0)
  - J_SLOT3: (77.2, 137.0)
  - J_SLOT4: (103.8, 137.0)
- The card insertion/removal force is applied at this socket bank. The rear support pair is deliberately placed near the bank, on its two outside ends.
- Existing copper is on F.Cu only: 763 routed segments, no vias and no copper zones in the inspected R0.3 file.

## 2. Four support-point proposal

Candidate mounting-hole centres, in MAINBOARD PCB coordinates:

| Ref | X (mm) | Y (mm) | Function |
|---|---:|---:|---|
| H1 | 18.0 | 4.0 | Front-left support |
| H2 | 120.0 | 4.0 | Front-right support |
| H3 | 7.0 | 145.0 | Rear-left support, close to slot bank |
| H4 | 117.0 | 145.0 | Rear-right support, close to slot bank |

- H3/H4 are 8 mm behind the slot centreline at Y=137 mm.
- H3 is 17 mm left of the first slot centre; H4 is 13.2 mm right of the fourth slot centre.
- The four points form a non-collinear support polygon. The slot bank lies between the rear supports; the card insertion forces therefore do not act on a long unsupported rear cantilever.
- Front supports are near the front board edge, with the left point shifted to X=18 mm to avoid the power connector footprint and its body.
- No extra central holes were placed between the 805 connectors: existing F.Cu tracks occupy some inter-slot gaps. Do not add central holes without a new copper/component clearance check.

## 3. Hole and hardware envelope used for this candidate

- NPTH hole: 3.2 mm diameter, intended as M3 clearance.
- Preliminary mounting spacer/washer envelope: 6.0 mm maximum outside diameter.
- Reference labels are on Cmts.User, not production silkscreen.
- This is a candidate hardware assumption, not a confirmed selected fastener. If actual standoff/washer OD is larger than 6 mm, re-check edge and component clearances.

## 4. Copper, pad and body clearance review

Distances below were measured from each hole centre to the nearest geometry in the original R0.3 PCB. “Hole-to-copper” is the distance remaining after subtracting the 1.6 mm hole radius. “6 mm hardware gap” is the remaining distance after subtracting a 3.0 mm radius envelope.

| Hole | Nearest F.Cu track edge from centre | Hole-to-track gap | Nearest pad edge from centre | Hole-to-pad gap | Nearest footprint body edge |
|---|---:|---:|---:|---:|---:|
| H1 | 5.98 mm | 4.38 mm | 6.36 mm | 4.76 mm | 4.00 mm (J_PWR) |
| H2 | 32.43 mm | 30.83 mm | 31.00 mm | 29.40 mm | 74.99 mm |
| H3 | 6.92 mm | 5.32 mm | 13.05 mm | 11.45 mm | 12.65 mm (J_SLOT1) |
| H4 | 9.92 mm | 8.32 mm | 9.39 mm | 7.79 mm | 8.95 mm (J_SLOT4) |

Minimum distances to the nearest Edge.Cuts boundary:
- H1: 4.0 mm centre-to-edge; 2.4 mm from the 3.2 mm hole edge.
- H2: 4.0 mm centre-to-edge; 2.4 mm from the hole edge.
- H3: 7.0 mm centre-to-edge; 5.4 mm from the hole edge.
- H4: 23.0 mm centre-to-edge; 21.4 mm from the hole edge.

For a 6 mm outside-diameter spacer/washer envelope:
- H1 has 1.0 mm nominal clearance to the board edge and 1.0 mm to the J_PWR footprint body.
- H2 has 1.0 mm to the board edge.
- H3 has 4.0 mm to the board edge and 9.65 mm to the J_SLOT1 footprint body.
- H4 has 21.0 mm to the board edge and 5.95 mm to the J_SLOT4 footprint body.
- Minimum 6 mm hardware-envelope gap to copper is approximately 2.98 mm at H1 and 3.92 mm at H3; H2/H4 are substantially larger.

The original board contains no copper zones, so there is no zone pour to clear. These are geometric measurements from the existing tracks, pads and footprint rectangles, not a KiCad DRC result. Physical connector housing, solder fillets/tails, screw head and tool-access envelopes still need the actual hardware dimensions.

## 5. What changed in the candidate PCB

- The R0.3 electrical baseline was preserved as the source.
- Four NPTH mounting-hole footprints H1…H4 were added in a separate candidate copy.
- Hole size is 3.2 mm.
- Existing tracks, pads, component placements, nets and Edge.Cuts were not intentionally changed.
- No routing was moved and no electrical topology was modified.
- Candidate file has 38 footprints, 763 segments and exactly four NPTH holes. Text/parenthesis balance was checked after the edit.
- KiCad DRC, 1:1 print inspection and physical chassis fit have **not** been run/confirmed.

## 6. Mechanical interpretation and next checks

- Use H1/H2 as the front support pair and H3/H4 as the support pair close to the card socket bank.
- The two rear points are the important anti-flex supports during card insertion/removal.
- Use matching-height spacers and ensure all four support faces are coplanar; otherwise the PCB can twist.
- The 6 mm hardware envelope is provisional. Verify chosen screw head/washer/standoff dimensions and tool access.
- Check the bottom solder protrusion and component lead envelopes at all four points. In particular H1 is closest to J_PWR body; H3/H4 are close to the 805 connector region.
- Confirm actual chassis internal width, depth, floor datum and available threaded locations before releasing mounting holes to fabrication.
- Confirm rack depth against the new working CAB-card envelope 50 × 200 mm. The user indicated a 250–300 mm deep rack is acceptable; exact chassis model remains open.

## 7. Release disposition

- Four support-point coordinates: **candidate placed**.
- Copper/pad geometry review: **passed as a static geometric clearance screen**.
- Physical hardware clearance: **provisional**.
- KiCad DRC: **not run**.
- Chassis fit and mounting hardware: **not verified**.
- Fabrication release: **not authorized**.
