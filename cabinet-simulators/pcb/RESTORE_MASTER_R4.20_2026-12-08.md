# RESTORE MASTER R4.20 — 2026-12-08 — 2×4 IDC low-profile cable envelope study

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Parent checkpoint: `5b14faac7c8edf788f17a2bc35a880621492a6ec`

## Connector hierarchy
1. Preferred: one 2×4 connector (two rows of four pins).
2. Fallback: two separate four-pin connectors only if 2×4 is mechanically/electrically unsuitable.
3. Last resort: four separate two-pin connectors only if both preceding options fail.
One external physical 1P8T selector; all eight selector feeds remain independent.

## Preferred PCB header and mating part
- Header: Amphenol FCI 75869-132LF, 2×4, 2.54 mm pitch, THT.
- Existing Variant 2 J_SEL footprint at (120.0,86.5) mm; courtyard 18.4×10.2 mm.
- Pad Ø1.70 mm, drill Ø1.02 mm, pitch 2.54 mm; fixed pad-edge gap 0.84 mm. No traces between adjacent pads; escape laterally.
- Mating candidate: Amphenol FCI 71600-208LF, 8-position IDC, low-profile strain relief.
- Standard-strain-relief alternative: 71600-008LF.
- 71600 low-profile strain-relief profile height: 14.8 mm max; standard: 16.8 mm max.
- For N=4 positions per row, low-profile cover width is (4×2.54+4.47)−0.08 = 14.55 mm.
- Cable entry can be oriented to either side; plan exit away from Slot 4 insertion corridor, subject to rack/cable-channel geometry.
- IDC family uses 28–30 AWG ribbon cable and is listed at 1 A continuous. Treat the mated cable assembly as 1 A-rated unless exact specifications establish otherwise.
- These receptacle profile dimensions are not a verified total mated height above the PCB.

## Verified net map
The J_SEL pad nets in the Variant 2 KiCad file were compared pin-for-pin with MAINBOARD_PAD_NETLIST_R0.3.csv:
- Physical row A pins 1/3/5/7: Slot1/2/3/4 SIM_A.
- Physical row B pins 2/4/6/8: Slot1/2/3/4 SIM_B.
All eight assignments match.

## Preliminary planar clearances
- Board outline: 140×170 mm.
- J_SEL courtyard: X=110.8…129.2 mm, Y=81.4…91.6 mm.
- Courtyard to right board edge: 10.8 mm.
- Slot 4 facing surface to J_SEL courtyard: 6.2 mm.
These are 2D only. Mated IDC body, cable exit, cable bend, extraction and strain relief still require 3D assembly verification.

## Fabrication constraints
- F.Cu only.
- Track width 1.00 mm absolute minimum; wider preferred.
- Copper edge clearance 1.00 mm absolute minimum; larger preferred.
- Do not route between J_SEL pads (fixed 0.84 mm gap).
- No B.Cu, vias or wire jumpers without approval.
- Keep PWR_0V separate from AGND.
- Maintain 16.0 mm local CAB-card insertion-path height limit using full physical envelopes.
- C5/C6 remain direct-solder, no-drill F.Cu lands as approved.

## Board state and next steps
- Variant 1 R0.4 untouched.
- Variant 2 remains 38 footprints, 0 track segments, 0 vias.
- Next: import exact 71600-208LF 3D model, verify mating orientation and cable exit, then continue placement/routing with broad copper corridors.
- No KiCad DRC, 3D fit, physical mating test or etch coupon has been completed.

**NOT FABRICATION READY.** The connector study is still preliminary and the Variant 2 board remains unrouted.
