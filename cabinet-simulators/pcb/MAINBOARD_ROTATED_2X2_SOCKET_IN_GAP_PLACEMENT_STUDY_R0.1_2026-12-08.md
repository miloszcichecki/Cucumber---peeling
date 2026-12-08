# MAINBOARD ROTATED 2×2 SOCKET IN INTER-SLOT GAP STUDY R0.1 — 2026-12-08

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Source PCB blob SHA: `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`

## 1. Objective

Test whether the real Amphenol FCI 75869-130LF 2×2 THT header can be placed rotated 90° in the 17.90 mm body-to-body corridor between adjacent 805 card connectors, closer to the output source pads than the rear Y=175 mm proposal.

This is still a geometry study only. No PCB edits are made.

## 2. Real connector dimensions used

Candidate header:
- Amphenol FCI 75869-130LF.
- 4 positions, 2×2, 2.54 mm pitch, vertical, shrouded, THT.
- Body footprint approx. 12.29 × 9.55 mm.
- Housing height approx. 9.57 mm.

Mating cable receptacle:
- Amphenol FCI 71600-104LF.
- 4 positions, 2×2, IDC.
- Housing height approx. 10.60 mm.
- 4-position variant is without strain relief.

Sources:
- https://www.amphenol-cs.com/product/75869130lf.html
- https://www.amphenol-cs.com/product/71600104lf.html
- https://www.tme.eu/en/details/71600-104lf/idc-connectors/amphenol-communications-solutions/

## 3. Inter-slot mechanical corridor

From the source PCB:
- Slot 1 805 body X envelope: 19.65…28.35 mm.
- Slot 2 805 body X envelope: 46.25…54.95 mm.
- Body-to-body X gap: 17.90 mm.
- Same gap repeats between Slots 3/4, shifted +53.2 mm.

Rotate the 75869-130LF header 90° in the PCB plane so the 9.55 mm body dimension lies across X and the 12.29 mm dimension lies along Y.

Candidate centers:
- Socket A between Slots 1/2: **(37.82,145.00) mm**.
- Socket B between Slots 3/4: **(91.02,145.00) mm**.

Socket A body envelope:
- X=33.045…42.595 mm.
- Y=138.855…151.145 mm.

Nominal lateral body clearances:
- To Slot 1 805 body: 4.695 mm.
- To Slot 2 805 body: 3.655 mm.

Socket B is symmetric:
- X=86.245…95.795 mm.
- Same Y envelope.
- 4.695 mm to Slot 3 body and 3.655 mm to Slot 4 body.

This is a plausible non-overlapping XY body arrangement, but the mating receptacle, cable exit, 805 insertion sweep and hand-soldering access have not been checked in 3D. The 3.655 mm minimum gap is not a generous service clearance.

## 4. Direct Slot 1/3 fanout geometry

For Socket A center (37.82,145), the 2×2 pad centers are:
- left column: (36.55,143.73) and (36.55,146.27);
- right column: (39.09,143.73) and (39.09,146.27).

Candidate direct assignment:
- Slot 1 SIM_A → (36.55,143.73).
- Slot 1 SIM_B → (36.55,146.27).
- Slot 2 SIM_A/SIM_B use the right column, subject to the bypass problem below.

For the two direct Slot 1 traces:
- source SIM_A: (26.52,138.98);
- source SIM_B: (26.52,146.90).
- minimum centerline distance between the two straight routes: **2.54 mm**.
- with 1.00 mm traces, nominal track-to-track edge gap: **1.54 mm**.
- static line-to-square-pad geometry gives minimum clearance to other same-row 805 pads of approximately **1.61 mm** for SIM_A and **2.29 mm** for SIM_B, using 2.2 mm square pad size and 1.00 mm trace width.

The same geometry applies to Slot 3 feeding Socket B.

This direct Slot 1/3 fanout is promising against the stated 1.00/1.00 mm track rules, but still needs checking against all other copper nets and exact connector pads.

## 5. Slot 2/4 remains obstructed

Slot 2 active output pads are at X=53.12 mm. Its opposite-row pads are at X=48.08 mm. A direct leftward route to Socket A crosses the opposite-row pad field.

Example:
- Slot 2 SIM_A source: (53.12,138.98).
- Candidate socket pad: (39.09,143.73).
- The straight route passes within approximately **0.876 mm center-to-center** of the opposite-row pad at (48.08,150.86), which is a definite collision.

The same mirrored obstruction applies to Slot 4 feeding Socket B.

Therefore Slot 2/4 outputs must route around the far/rear end of their 805 connector bodies before returning to the local socket, or the connector/pin architecture must be deliberately changed and approved. Do not route through the unconnected opposite-row pads.

The 805 connector body extends approximately Y=110.5…163.5 mm. A rear bypass must clear Y>163.5 mm and then return to the socket pads. The 140×170 board has only about 6.5 mm beyond the nominal body end; 185/200 mm depth options provide more bypass margin.

## 6. Comparison with rear Y=175 placement

The Y=175 option clears the 805 connector body in Y but:
- direct SIM_A/SIM_B routes have only about0.963 mm minimum centerline spacing for the candidate straight-line assignment, failing the 2.00 mm centerline requirement;
- the opposite-row pad obstruction for Slot 2/4 remains.

The Y=145 rotated option:
- allows direct Slot 1/3 output fanout with 2.54 mm minimum centerline spacing;
- has a plausible lateral connector-body fit in the inter-slot gap;
- still requires Slot 2/4 rear-end bypass routes;
- may allow a 140×170 board outline, but the rear bypass corridor is tight and not proven.

## 7. Next work

1. Build explicit non-crossing rear-bypass routes for Slot 2 and Slot 4 to the right-column pads of their local 2×2 socket.
2. Check those routes against all four socket pads, all 805 pads, mounting holes and every shared net.
3. Lay out +12V, -12V, PWR_0V, CAB_INPUT and AGND around the output routes with 1.00 mm minimum track width and 1.00 mm track-to-track edge gap.
4. Check the mating 71600-104LF body/cable exit and 805 insertion/removal in 3D.
5. Compare 140×170, 140×185 and 140×200 only after the rear bypass is drawn.

## 8. Verification status

- Real connector family and body dimensions used as provisional mechanical inputs.
- Inter-slot body clearances calculated from the source PCB footprint envelopes.
- Direct Slot 1/3 route spacing and same-row pad clearances calculated.
- Slot 2/4 direct-route obstruction confirmed.
- No PCB footprint, track, net assignment, outline or mounting hole changed.
- No complete 1.00/1.00 mm route has been demonstrated.
- No KiCad DRC, 3D Viewer, connector mating-envelope test or physical toner-transfer test was run.
