# MAINBOARD SELECTOR HARNESS CONNECTOR OPTIONS R0.1 — 2026-12-08

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Source PCB: `cabinet-simulators/pcb/MAINBOARD_4SLOT_MOUNTING_CANDIDATE_R0.4.kicad_pcb`
Source PCB blob SHA: `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`

## 1. User-confirmed architecture

- Exactly **one external physical 1P8T selector**.
- Eight independent simulation outputs (two from each of four CAB card slots) must reach that selector by eight separate signal conductors.
- Connector count and pin ordering on MAINBOARD are flexible. User accepts considering one, two or four connector groups, including more than one physical connector on MAINBOARD.
- This does **not** authorize two selector switches. There is one selector only.
- The selector common remains a separate ninth conductor/pad `CAB_SELECTED` routed onward to MAINBOARD 2. It is not one of the eight simulation-output conductors.
- Preserve separation of `AGND` and `PWR_0V`; preserve eight independent output nets.

## 2. Actual source output-pad coordinates

From the source MAINBOARD R0.4:
- Slot 1 output pads: x=26.52; SIM_A y=138.98; SIM_B y=146.90 mm.
- Slot 2: x=53.12; same Y coordinates.
- Slot 3: x=79.72; same Y coordinates.
- Slot 4: x=106.32; same Y coordinates.

Source A/B separation: 7.92 mm. All eight pads are fixed THT connector pads; their geometry cannot be widened or moved independently without changing the card connector footprint.

## 3. Topology alternatives

### A. One 2×4 eight-output connector group

- All eight output nets converge on one connector region.
- For a directly comparable hypothetical centered header at center (75.00,175.00) mm, orientation 0°, with pad centers x=71.19, 73.73, 76.27, 78.81 mm and rows y=173.73/176.27 mm, mapping Slot 1 to the leftmost pair through Slot 4 to the rightmost pair, the endpoint Manhattan lower bound is approximately **361.0 mm**. This is a geometry calculation for that explicit hypothetical endpoint, not the existing J_SEL placement. The separate earlier rear-header study used a different header position at x≈120 mm and gave 685.1 mm; those numbers must not be conflated.
- Advantages: one physical cable/connector group; simple harness grouping.
- Disadvantages: highest convergence density; requires eight tracks and eight pad escapes to be brought into one compact region. With the home-fabrication rule, eight parallel tracks alone need 15 mm ideal corridor width (8 mm copper + 7 mm gaps), before margins and fanout.

### B. Two 4-output connector groups (2×2 per group)

- Group 1 collects Slot 1 + Slot 2; Group 2 collects Slot 3 + Slot 4.
- Both connector groups connect by separate cable bundles to the same external 1P8T selector.
- No single verified endpoint lower-bound number is carried forward for this option yet; it depends strongly on the two actual connector centers, pad arrangement and pair mapping. The two-group option should be recalculated after exact connector footprints are selected.
- Advantages: halves the number of outputs converging at each connector; gives more freedom to place the two groups in separate routing regions.
- Disadvantages: still requires each pair of slots to converge; connector locations and pin order must be coordinated with the fixed card slots.

### C. Four 2-output connector groups (one 2-pin connector per card slot)

A geometry-only placement trial was calculated to test the benefit of local collection:
- Source pair centers by slot: x=26.52, 53.12, 79.72, 106.32 mm.
- Hypothetical connector pair centers: x=37.0, 63.8, 90.0, 117.0 mm.
- Hypothetical target pad rows: y=162.73 and 165.27 mm (2.54 mm pair spacing), preserving A/B order.
- Manhattan lower-bound sum for the eight source-to-connector nets: approximately **253.1 mm**.
- This is about 108 mm less than the explicit centered 2×4 hypothetical endpoint estimate above. The two 4-output connector arrangement at centers (39.82,175) and (93.02,175) is documented separately with a 352.72 mm lower bound.

The four 2-pin connectors are only a geometric concept. Their footprints, body dimensions, cable exit directions, THT pad geometry, voltage/audio suitability, strain relief and real mating plugs have not been selected. Their proposed positions lie in/near inter-card regions; the future CAB-card component and solder envelopes may make some positions unusable. The candidate at x≈117 is outside the slot-4 plane but still needs mounting/edge clearance.

## 4. Important interpretation of the length figures

The figures above are endpoint Manhattan lower bounds for the stated hypothetical endpoints, not routed lengths, not a proof of one-layer routability and not a DRC result. They omit:
- pad fanout geometry and the requirement to leave the 805 active pad row laterally;
- 1.00 mm track width and 1.00 mm copper-edge clearance around every track;
- actual connector pad pitch, pad size and body courtyard;
- shared +12V, -12V, PWR_0V, CAB_INPUT and AGND distribution;
- card-component bodies, leads, solder joints and insertion/removal envelope;
- cable plug and bend/strain-relief envelope.

The four-connector option has the best geometric lower bound because each output pair is collected locally. It is not automatically the best finished design: four connector bodies and cable plugs may consume the inter-card corridors or conflict with the vertical CAB cards.

## 5. Electrical and harness implications

- One 2-pin connector per slot is a natural mapping: pin 1 = `SLOTn_SIM_A_OUT`, pin 2 = `SLOTn_SIM_B_OUT`.
- Four independent 2-conductor cable runs then carry the eight throws to the single external 1P8T selector. They may be bundled physically, but must remain electrically separate.
- The selector's common lug is a separate conductor `CAB_SELECTED` returning to the MAINBOARD 2 input interface.
- Do not connect any output conductors together on MAINBOARD or in the harness.
- External selector lug numbering must follow the actual switch manufacturer's datasheet; do not infer it from MAINBOARD connector pin numbering.

## 6. Next engineering checks

1. Compare exact available THT connector families with two-pin and four-pin variants, including footprint/pad pitch and plug body.
2. Place four 2-pin connectors in candidate inter-card/rear regions and calculate full 3D clearance against card PCB planes, component bodies, solder and card extraction path.
3. In parallel, place two 4-pin connectors and one 8-pin connector as alternatives, keeping the same electrical endpoint semantics.
4. Route the eight outputs together with all shared power/ground/CAB_INPUT nets at >=1.00 mm track width and >=1.00 mm copper-edge clearance. Avoid crossing fixed 805 pads; escape output pads laterally.
5. Keep the existing nine isolated wire-solder-pad concept as a fallback, not as a requirement if user-approved plug connectors make assembly safer.
6. Do not edit the production PCB, net map or harness pinout until an exact connector footprint and a complete route are demonstrated.

## 7. Status and limitations

- No PCB footprint, track, net assignment, outline or harness pinout was changed.
- No connector family was selected.
- No complete 1.00/1.00 mm route was demonstrated.
- No KiCad DRC, 3D Viewer, connector mating-envelope check or physical test was run.
- This report is a placement/topology comparison based on source pad coordinates and explicit hypothetical connector pad coordinates.
