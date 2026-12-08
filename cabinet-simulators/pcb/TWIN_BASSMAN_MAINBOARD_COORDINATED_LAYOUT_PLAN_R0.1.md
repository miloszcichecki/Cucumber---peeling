# Twin/Bassman daughtercard + MAINBOARD — coordinated PCB layout plan R0.1

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Status: placement/routing plan. Not a fabrication release.

## Daughtercard

Carry forward the controlled R0.7 network without value or topology changes:
- 5 × TLE2074AIN DIP14 (20 amplifier sections);
- 67 filter resistors, R68 configurable 0 Ω AGND/PWR_0V bond;
- 26 signal capacitors;
- 10 × 100 nF local bypass;
- 2 × 10 µF local bulk;
- 805 16P edge interface, eight active functional contacts on one card face, opposite face NC;
- 5 mm full-width upper retention keepout on both faces.

The legacy component placement generator is not used as a fabrication source. Its shelf packing and zero-track output are discarded. The corrected physical pin manifest is authoritative for IC pad numbers.

## MAINBOARD

Functional sections, in order:
1. four 805 16P sockets along the card bank, identical active-face orientation;
2. central 3-position +12V/PWR_0V/-12V screw terminal and rail distribution;
3. U6 TLE2071AIP input buffer and 1 MΩ input resistor;
4. single-pole 8-throw output selector bus and keyed selector harness;
5. one-way CAB_SELECTED connection to MAINBOARD 2 and test points.

Four slots each expose eight active logical contacts; opposite-face contacts are NC. Each physical card contains two independent simulations, SIM_A and SIM_B. Four cards provide eight simulations. Both inputs on each card receive the common CAB_INPUT bus; eight distinct SLOTn_SIM_A_OUT/SLOTn_SIM_B_OUT nets feed the eight 1P8T throws. J_SEL.9 is CAB_SELECTED and goes directly to MAINBOARD 2. MAINBOARD 2 owns microphone processing and system output; no audio returns to MAINBOARD 1.

## Routing constraints

- Home-etch target: single copper layer where practical; any crossovers must be explicit insulated THT wire links, listed by reference and shown on assembly drawing. No hidden plated vias.
- Use THT resistors and film capacitors; DIP sockets for all ICs.
- Separate AGND signal reference from PWR_0V high-current decoupling return. Do not pour them together.
- Keep local bypass loops short at every IC supply pair.
- Use conservative 0.5 mm minimum signal track and 1.0 mm initial rail trunk pending current/temperature calculation; these are design targets, not verified DRC constraints.
- Keep feedback paths compact around each op-amp section; do not place connector or rail trunks through summing nodes.
- Add reference/value silkscreen and polarity/orientation marks.
- Maintain access to R68 and all IC sockets for service.

## Geometry status

- Daughtercard legacy envelope 120 × 58 mm is a preliminary mechanical datum, not frozen.
- MAINBOARD legacy envelope 100 × 140 mm is preliminary, not frozen.
- 805 family pitch 3.96 mm and 16P are selected; public listing suggests 53 × 8.7 × 16.3 mm envelope and 46 mm mounting-hole spacing. Exact dimensions and hole/tail details are not authoritative enough for drill/footprint release.
- Four sockets require spacing/retention/chassis stack-up review. Do not blindly preserve the earlier 25 mm card pitch if the 805 bodies or card widths interfere.
- Connector edge-pad width/length, board thickness and insertion datum are OPEN pending actual 805 drawing/sample.

## Verification gates

1. Netlist audit: 112 unique references and complete physical DIP14 pin mapping.
2. Schematic review against R0.7 SPICE and component manifest.
3. Footprint/pad-number audit for every component.
4. Mechanical fit: four 805 sockets, daughtercard thickness, insertion depth, retention bar and chassis.
5. Copper routing review and jumper list.
6. ERC and DRC using KiCad CLI/GUI in a real KiCad environment.
7. Print scale verification (100 mm calibration bar), mirrored copper artwork, drill drawing, assembly drawing and BOM.
8. Only after all gates pass label the pair fabrication-ready.

## Current blockers are engineering checks, not scope questions

- exact 805 mechanical drawing / physical sample dimensions and pin numbering;
- no KiCad CLI/pcbnew available in current execution environment;
- full route/copper and DRC still to be completed.


## Selector architecture revision — R0.2 (2026-12-08)
The user approved replacing the earlier 2P8T input/output selector with a single 1P8T output-only selector. All eight module inputs receive U6 BUFFER_OUT in parallel. Only the eight independent outputs are switched. The 1P8T common connects directly to OUTPUT. The earlier 2P8T description in historical layout planning is superseded and must not be used for wiring.
