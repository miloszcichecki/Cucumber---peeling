# MAINBOARD TONER-TRANSFER REDESIGN CALCULATIONS R0.2 — 2026-12-08

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Source PCB: `cabinet-simulators/pcb/MAINBOARD_4SLOT_MOUNTING_CANDIDATE_R0.4.kicad_pcb`
Source PCB blob SHA: `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`
Pad/net manifest: `cabinet-simulators/pcb/MAINBOARD_PAD_NETLIST_R0.3.csv`
Pad/net manifest blob SHA: `319d9e0e90be0032c66c5110febc72892b1d36f8`

## 1. Locked fabrication rules

User reconfirmed:
- F.Cu track width >= **1.00 mm**.
- Edge-to-edge gap between separate tracks >= **1.00 mm**.
- Wider tracks and larger gaps are preferred wherever possible.
- Single-sided copper remains the current design constraint; no vias/B.Cu and no unapproved wire links or topology changes.
- These constraints apply to the complete MAINBOARD redesign.

A straight bundle of N parallel tracks at exactly 1.00 mm width and 1.00 mm edge gap needs:
`W = N × 1.00 + (N - 1) × 1.00 = 2N - 1 mm`.
Therefore:
- 2 tracks: 3 mm bundle width.
- 4 tracks: 7 mm.
- 6 tracks: 11 mm.
- 8 tracks: 15 mm.
This is the ideal geometric minimum, excluding outer margins, pad fanout, bends, and clearance to unrelated copper.

## 2. Source geometry and electrical consistency

Static text parse of R0.4:
- Outline: **140 × 170 mm**.
- PCB thickness: 1.6 mm.
- 38 footprints, including four 805 slots, two ICs, passives, harness connectors, test points and four mounting-hole candidates.
- 114 active pad/net assignments across 27 nets.
- 763 F.Cu segments, approximately 3,750.1 mm total routed length.
- Existing track widths: 755 × 0.20 mm, 7 × 0.45 mm, 1 × 0.15 mm.
- All parsed routed segments are on F.Cu; no B.Cu segments in this segment audit.
- Track coordinate envelope: X=6.92…126.81 mm, Y=10.00…150.86 mm.

Cross-check: all 114 non-NC rows in `MAINBOARD_PAD_NETLIST_R0.3.csv` match the 114 active footprint pad/net assignments in the R0.4 PCB exactly. No mismatches or duplicate active pad keys were found. This validates the correspondence of this manifest to this PCB revision; it does not prove that the electrical architecture itself is correct.

## 3. Routing load by net

The current routed length is concentrated in these nets:

| Net | Segment count | Routed length (mm) | Design implication |
|---|---:|---:|---|
| PWR_0V | 85 | 730.4 | Major shared return; must be re-planned as a robust trunk/tree |
| +12V | 59 | 469.9 | Shared positive supply distribution |
| -12V | 62 | 427.3 | Shared negative supply distribution |
| AGND | 55 | 349.8 | Separate analogue reference; do not merge with PWR_0V |
| CAB_INPUT | 76 | 261.9 | High-fanout buffered input bus to eight simulation inputs |
| SLOT1_SIM_B_OUT | 39 | 227.0 | One of eight independent selector feeds |
| SLOT1_SIM_A_OUT | 25 | 171.3 | One of eight independent selector feeds |
| Remaining nets | — | — | Includes six other slot-output feeds, line input conditioning and mode/output signals |

The eight slot-output nets are separate and must remain separate until the external 1P8T selector. They must not be combined or grouped into duplicated model-family outputs.

## 4. Eight-output selector corridor calculation

Current source pads:
- J_SLOT1 output pads: X=26.52 mm, Y=138.98 / 146.90 mm.
- J_SLOT2: X=53.12 mm, Y=138.98 / 146.90 mm.
- J_SLOT3: X=79.72 mm, Y=138.98 / 146.90 mm.
- J_SLOT4: X=106.32 mm, Y=138.98 / 146.90 mm.

J_SEL destination pad pairs:
- Slot 1: X=116.19 mm, two row positions Y=87.77 / 85.23 mm.
- Slot 2: X=118.73 mm, two row positions.
- Slot 3: X=121.27 mm, two row positions.
- Slot 4: X=123.81 mm, two row positions.

At the user minimum, eight traces routed side-by-side require a theoretical **15 mm corridor** (8 mm copper + 7 mm gaps). The destination pad pitch of the 2×4 2.54 mm header provides enough nominal center spacing for a 1 mm track and 1 mm gap between neighboring destination pads/tracks, but the fan-in and bends still need explicit geometry checks.

Important: the existing output nets are ordered monotonically by slot number at the selector, so a no-crossing ordering appears possible in principle. This is only a topology/order observation, not a proof of a complete single-layer route. The source pair for each slot is vertically separated by 7.92 mm, while the selector row separation is 2.54 mm; each pair must be fanned into the connector with controlled clearance.

## 5. Shared buses and power

Pad counts from the actual PCB:
- PWR_0V: 13 pads.
- AGND: 13 pads.
- +12V: 12 pads.
- -12V: 12 pads.
- CAB_INPUT: 11 pads.

All four rails feed four card sockets and local circuits. The redesign should use a deliberately planned distribution tree/trunk rather than many narrow branches. Width above 1.00 mm must be determined after confirming maximum card current, supply source capacity, copper temperature rise and acceptable voltage drop. Do not invent a current budget from the present layout.

AGND and PWR_0V remain separate nets. Their intentional connection, if any, must remain exactly as approved in the circuit architecture; do not join them just to simplify routing.

## 6. Front-to-back board-depth scenarios

The card slot centers remain provisionally:
- X = 24.00, 50.60, 77.20, 103.80 mm.
- Y = 137.00 mm.
- Pitch = 26.60 mm.
- Card depth datum = Y=37…237 mm.

Board-depth comparison, retaining 140 mm width:

| Board outline | Gross area | Added area vs 140×170 | Added Y region |
|---|---:|---:|---|
| 140 × 170 mm | 23,800 mm² | baseline | none |
| 140 × 185 mm | 25,900 mm² | +2,100 mm² (+8.82%) | Y=170…185 |
| 140 × 200 mm | 28,000 mm² | +4,200 mm² (+17.65%) | Y=170…200 |

The new area is behind the current board edge in the card-depth direction. Since the CAB cards extend to Y=237 mm, this added board area remains within the card-depth envelope. It is not automatically free for tall components: the vertical card-plane clearance rules remain applicable, and only low-profile routing/parts may occupy regions that overlap the card planes.

The additional area can help only if the connector/selector/functional blocks and their routes are deliberately redistributed. Merely extending Edge.Cuts while leaving all components and routes in place does not solve the internal routing bottlenecks.

**Preliminary geometric preference:** carry both 185 mm and 200 mm into the placement study. Do not yet choose one. 200 mm offers twice the added gross area of 185 mm, but mechanical fit, mounting points, card extraction, retainer and rear/front access must be checked before approval.

## 7. Component/block map from current placement

Current functional regions:
- Input and power entry: approximately X=7…44, Y=10…50.
- Balanced-line input conditioning and pad selection: approximately X=10…81, Y=60…116.
- INA2134 / mode / output buffer region: approximately X=72…102, Y=97…113.
- Four card sockets: X=24.0…103.8, centered at Y=137.
- Selector header J_SEL: approximately X=116…124, Y=85…88.
- Mounting-hole candidates: H1 (18,4), H2 (120,4), H3 (7,145), H4 (117,145).

The present selector connector sits to the right of the card bank and close to H4; this placement should be reconsidered as part of the routing study. Do not move mounting holes or connector locations in the production candidate without mechanical checks.

## 8. Calculated findings and next design actions

1. The source PCB cannot be repaired by widening existing traces in place. The complete 27-net route graph needs a fresh placement/routing plan.
2. The eight selector outputs can theoretically fit in a 15 mm straight bundle at the exact minimum, but fan-in geometry, pad escape and the rest of the board must be checked.
3. The four supply/ground networks and CAB_INPUT are the largest shared-routing loads. Their trunks and branch order should be planned before individual signal routes.
4. The current right-hand selector region and card-bank fanout are likely the main single-layer congestion area.
5. The 185 mm and 200 mm board-depth scenarios both remain live. 200 mm is not yet a recommendation or a mechanical approval.
6. Next calculation: build a placement/block diagram for the three depths, preserve fixed slot geometry, reserve a 15 mm minimum output-bundle corridor, and lay out wide power/ground/input trunks before estimating whether all nets can route at 1.00/1.00 mm.

## 9. Status

- Source PCB and net manifest parsed.
- Active pad/net consistency cross-check passed (114/114).
- Per-net route lengths and eight-output corridor minimum calculated.
- 170/185/200 mm gross board-area comparison calculated.
- No PCB file changed.
- No complete new routing exists.
- No KiCad DRC, 3D Viewer or physical toner-transfer test was run.
