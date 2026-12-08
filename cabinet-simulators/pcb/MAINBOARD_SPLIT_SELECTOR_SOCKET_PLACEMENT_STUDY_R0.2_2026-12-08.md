# MAINBOARD SPLIT SELECTOR SOCKET PLACEMENT STUDY R0.2 — 2026-12-08

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Source PCB: `cabinet-simulators/pcb/MAINBOARD_4SLOT_MOUNTING_CANDIDATE_R0.4.kicad_pcb`
Source PCB blob SHA: `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`

## 1. Corrected architecture from user clarification

There is exactly **one physical external 1P8T selector**.

MAINBOARD is to have **two separate four-signal sockets**, both wired to that one selector:
- Socket A carries SLOT1_SIM_A_OUT, SLOT1_SIM_B_OUT, SLOT2_SIM_A_OUT, SLOT2_SIM_B_OUT.
- Socket B carries SLOT3_SIM_A_OUT, SLOT3_SIM_B_OUT, SLOT4_SIM_A_OUT, SLOT4_SIM_B_OUT.

The two harnesses meet at the same physical selector. This is not a two-selector architecture.

The user explicitly confirmed that selector pin order is unrestricted and may be chosen to suit the PCB routing. The two sockets may be placed in different areas of MAINBOARD if that improves routing.

All eight outputs remain electrically independent up to the single external selector. Do not merge any output nets on MAINBOARD.

## 2. Source coordinates used

Actual output pads from the R0.4 PCB:
| Slot | SIM_A source (mm) | SIM_B source (mm) |
|---|---:|---:|
| 1 | (26.52, 138.98) | (26.52, 146.90) |
| 2 | (53.12, 138.98) | (53.12, 146.90) |
| 3 | (79.72, 138.98) | (79.72, 146.90) |
| 4 | (106.32, 138.98) | (106.32, 146.90) |

The slot centers are X=24.0, 50.6, 77.2 and 103.8 mm. Active output pad rows are common across all four slot footprints.

## 3. Candidate socket format and placement

For the placement study only, model each four-signal socket as a compact 2×2, 2.54 mm pitch THT header:
- four pads at local offsets X=±1.27 mm, Y=±1.27 mm;
- nominal pad size 1.7 mm (provisional model);
- exact connector family, latch/keying, shroud and mating cable part are not selected by this study.

Preferred placement on a 140 mm wide MAINBOARD:
- Socket A center: **(39.82, 175.00) mm**.
- Socket B center: **(93.02, 175.00) mm**.
- Both sockets use the same orientation so the SIM_A row is at Y=173.73 and SIM_B row at Y=176.27 mm.
- Socket A lies in the inter-card corridor between slot planes 1 and 2.
- Socket B lies in the inter-card corridor between slot planes 3 and 4.

Pin assignment selected purely to preserve monotonic, non-crossing order:
- Socket A left column: Slot 1 SIM_A / SIM_B.
- Socket A right column: Slot 2 SIM_A / SIM_B.
- Socket B left column: Slot 3 SIM_A / SIM_B.
- Socket B right column: Slot 4 SIM_A / SIM_B.

This mapping is not a constraint on the external selector's terminal numbering. Harness wiring may map these two four-wire groups to whichever selector terminals are convenient.

## 4. Manhattan lower-bound calculation

Using the exact source pad coordinates and the candidate 2×2 socket pad coordinates, the sum of shortest rectilinear endpoint distances is:

| Group | Candidate socket center | Four-net Manhattan lower bound |
|---|---:|---:|
| Slots 1+2 | (39.82, 175.00) | 176.36 mm |
| Slots 3+4 | (93.02, 175.00) | 176.36 mm |
| **Total** | — | **352.72 mm** |

Comparison with one central 2×4 header:
- Single 2×4 header centered at (66.42, 175.00), with 2.54 mm pitch columns and two rows: **448.96 mm** total Manhattan lower bound.
- Two 2×2 sockets: **352.72 mm**.
- Reduction: **96.24 mm**, approximately **21.4%**, versus the central single 2×4 header.

Comparison with the previous far-right rear J_SEL study:
- One 2×4 header at (120,175), 180°: **685.12 mm**.
- Two 2×2 sockets: **352.72 mm**.
- Reduction: **332.40 mm**, approximately **48.5%**, versus that far-right placement.

Alternative pairings were also evaluated:
- Slots 1+2 and 3+4: 352.72 mm total — best.
- Slots 1+3 and 2+4: 459.12 mm total.
- Slots 1+4 and 2+3: 459.12 mm total.

These are endpoint Manhattan lower bounds only. They are not predicted routed lengths and do not prove that the complete single-layer 1.00/1.00 mm routing is feasible.

## 5. Why adjacent slot grouping is preferred

The two local 2×2 sockets preserve the order of the four source nets in each group:
- slot order remains left-to-right;
- SIM_A remains on one connector row;
- SIM_B remains on the other connector row;
- no output-net crossings are required by the endpoint ordering.

For each socket, the left/right columns are assigned to the two adjacent slots. This avoids routing a slot-1 output to a right-side pin while slot-2 is routed to a left-side pin.

The source A/B separation is 7.92 mm; the candidate socket row separation is 2.54 mm. Each pair must converge toward its socket while retaining A/B order.

## 6. 1.00 mm / 1.00 mm toner-transfer implications

Mandatory manufacturing constraints remain:
- minimum track width: 1.00 mm;
- minimum track-to-track copper edge clearance: 1.00 mm;
- wider traces and larger clearances preferred.

At 2.54 mm connector pad pitch, two parallel 1.00 mm tracks have 1.54 mm edge-to-edge spacing, so the nominal track-to-track rule is geometrically possible along the two connector rows.

However, the provisional 1.7 mm THT pads at 2.54 mm pitch have only 0.84 mm copper edge gap between adjacent pads. This is fixed connector pad geometry, not track-to-track spacing. The traces must fan out outward from the pads; they must not be threaded between adjacent pads. Track-to-pad clearances and solder-mask/etch robustness still require explicit geometry checking.

The four source outputs in each group must escape laterally from the 805 active pad row. No track may be routed through the narrow gap between adjacent 2.2 mm 805 pads: with 3.96 mm pitch, the pad-to-pad copper gap is only 1.76 mm, insufficient for a 1.00 mm track plus 1.00 mm clearance on both sides. The routes must leave the pad row into the side corridors and then converge toward their local socket.

## 7. Important unresolved full-board interactions

This placement is promising, but the complete board must still route:
- +12V;
- -12V;
- PWR_0V;
- CAB_INPUT (both input contacts on every slot as required by the netlist);
- AGND;
- all eight independent simulation outputs.

PWR_0V and AGND remain distinct nets.

The two proposed socket positions are in the gaps between card planes. This avoids placing the connector bodies directly on the card center planes, but does not yet prove 3D compatibility with the actual CAB-card components, solder tails, mating plug or cable bend radius. The final CAB-card component layouts are not complete, so the inter-card volume cannot be assumed empty.

The connector part itself is still provisional. Before final footprint placement, choose an actual four-position connector and mating cable/receptacle with a known drawing. The connector must be easy to mate/unmate and suitable for the user's assembly method.

## 8. Board-depth implications

Candidate centers at Y=175 mm fit on a 140×185 mm board only with a tight rear-edge margin depending on the real connector body and mating plug. A 140×200 mm outline gives 25 mm nominal board-edge distance from the socket center and is mechanically more forgiving.

The socket centers at Y=175 are inside the CAB-card depth envelope Y=37…237 mm. Their 3D clearance against card-mounted components must be checked before approval.

A 140×200 outline is therefore the safer mechanical study candidate for these rear sockets, but the board outline is not approved by this report. The 140×185 option remains possible if the selected connector and cable envelope fit.

## 9. Next design work

1. Preserve the source R0.4 PCB and current electrical netlist as the baseline.
2. Build an explicit pad-fanout sketch for each of the eight outputs using the two local socket positions.
3. Lay out +12V, -12V, PWR_0V, CAB_INPUT and AGND trunks/branches around those output corridors, maintaining the 1.00/1.00 mm track rules.
4. Compare the 140×185 and 140×200 outlines with the actual connector body, plug and cable exit envelope.
5. Check whether the 1.00/1.00 mm single-sided topology is feasible before editing the production PCB.
6. Only after a complete route is demonstrated should a new PCB candidate be created. Never overwrite the R0.4 source.

## 10. Verification status

- Source pad coordinates were taken from the actual R0.4 KiCad text.
- Manhattan lower bounds were calculated from the source pads and explicit candidate socket pad coordinates.
- Alternative two-pair groupings were compared.
- No PCB footprint, track, net assignment, outline or mounting hole was changed.
- No complete 1.00/1.00 mm route has been demonstrated.
- No KiCad DRC, 3D Viewer, connector mating-envelope check or physical toner-transfer test was run.


## 11. Recheck against the user's 1.00 mm copper-clearance fabrication target

The provisional 2.54 mm pitch / 1.7 mm pad model above leaves only:
- 2.54 - 1.70 = **0.84 mm copper edge gap** between adjacent pads.

Although the user's mandatory rule was stated specifically for track-to-track spacing, the user also prefers at least 1.00 mm copper separation wherever pad geometry permits. Since connector choice is still open, the 0.84 mm pad gap should not be carried forward as the preferred connector candidate.

A wider-pitch alternative was calculated:
- 2×2 connector pitch: **3.96 mm** in both axes.
- Assumed THT pad diameter/width: **2.20 mm** (provisional; exact footprint must be selected).
- Pad-to-pad copper edge gap: 3.96 - 2.20 = **1.76 mm**.
- Socket centers remain (39.82,175.00) and (93.02,175.00) mm.
- For socket A, target pad columns are X=37.84 and 41.80 mm; target rows are Y=173.02 and 176.98 mm.
- Socket B uses the same local offsets around its center.
- Mapping remains Slot 1 / Slot 2 to socket A left/right columns and Slot 3 / Slot 4 to socket B left/right columns; SIM_A and SIM_B remain on separate rows.

Recalculated endpoint Manhattan lower bound:
- Per two-slot group: **173.52 mm**.
- Both groups: **347.04 mm**.
- This remains close to the 352.72 mm 2.54 mm-pitch result because the wider pitch is balanced by slightly different endpoint offsets. It is also substantially better than the 448.96 mm central 2×4 hypothetical connector.

The 3.96 mm-pitch option is the preferred geometry model for further work, subject to exact connector availability and body dimensions. A 5.08 mm-pitch locking connector may also be considered if its plug/body envelope fits the inter-card corridors.

Important:
- The 3.96 mm pad gap calculation does not prove track-to-pad clearances or fanout legality.
- The eight outputs still must leave the 805 active pad rows laterally; no track may be threaded between adjacent 805 pads.
- Connector body, plug and cable exit dimensions must be checked against the CAB-card 3D envelopes.
- No PCB footprint or track was modified; this remains a placement study.
