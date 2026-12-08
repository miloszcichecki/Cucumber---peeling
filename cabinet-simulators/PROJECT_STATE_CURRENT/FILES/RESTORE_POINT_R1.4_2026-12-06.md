# CAB FENDER — restore point R1.4 — 2026-12-06

**Branch:** `cab-fender-twin-bassman`  
**Parent:** R1.3 (`c362eb85d654b5ac900a4e0505ee9b07906c3d20`)  
**Architecture decision:** central input selector selects one cabinet module across an expandable set of dual-module cards.

## 1. User-confirmed system architecture

The project is not limited to one Twin/Bassman card. The intended system may grow to approximately four cards, with two independent cabinet simulators on each card. Initial card:
- Twin Reverb 2×12, two Jensen C12N.
- Tweed Bassman 5F6-A 4×10, four Jensen P10R.

Future cards may add other cabinet types, two independent modules per card. Provision architecture for up to eight module choices if four cards are populated, without requiring all cards or modules in the initial build.

## 2. Central selection topology

`Input → common protection / optional unity buffer → CENTRAL SELECTOR → selected cabinet module on selected card → common line output → separate common microphone-simulator board`

The selector is before the cabinet modules and selects the actual destination module, not merely an output between the first card's Twin and Bassman paths.

Initial positions are Twin and Bassman. Future positions are added for each module on future cards. Only one module is selected/connected at a time. Inactive modules must not load or contaminate the selected signal path.

A common input buffer is allowed if wideband, low-noise, high-impedance, adequately headroomed and neutral. It performs no cabinet-specific tone shaping.

Selector implementation remains open: rotary switch, relay matrix or suitable analogue switch network. Evaluate source/load impedance, on-resistance, distortion, noise, isolation, break-before-make operation, power-off state and switching transients before selecting components. Do not assume a particular switch IC or pole count yet.

## 3. Card-level architecture

Each physical cabinet card carries two independent cabinet-simulator modules and shares the system power/backplane connector. All filters, gain/feedback networks, compensation and calibration elements remain dedicated to each module.

Shared system infrastructure may include power supply/backplane, ground reference, input connector/protection, common input buffer, selector control and final output connector. Shared elements require noise, headroom and crosstalk verification.

The two modules on a card must never be summed. The central selector routes input to one selected module. The selected module's output is routed to the common output and then the separate microphone-simulator board.

## 4. Microphone boundary

Microphone simulation remains on a separate downstream board. All cabinet cards are cabinet-only: no microphone frequency response/type, polar pattern, placement, angle/axis, distance, proximity effect, room response, reflections or reverb.

## 5. Preserved status and open gates

- R1.3 dual-module card concept is retained, but its local post-filter Twin/Bassman selector is superseded by this system-level central input selector architecture.
- Driver-array impedance R0.2: ngspice 45.2 PASS against analytical values for both arrays at 100 Hz, 1 kHz and 10 kHz.
- Ideal parallel-MFB analytical check: 2,001 points, PASS under declared error limits.
- Corrected R0.2 upper-band deck execution: GitHub Actions run 47706493847 SUCCESS; ideal op amps only. Numeric measured-vector comparison is still not implemented.
- Low-frequency R0.4 network: analytical ideal-op-amp reconciliation exists; real-op-amp and full-band validation remain open.
- Bassman net volume/slot geometry remain provisional. 75.4 L and 80 Hz are screening assumptions, not confirmed cabinet construction data.
- OPA1679IDR is only a candidate. TI OPA167x PSpice/TINA archive has not yet been downloaded, inspected or validated in ngspice.
- No cabinet path is complete or fabrication-ready. No final BOM/PCB release.

## 6. Next engineering sequence

1. Preserve the central-selector modular architecture in the system interface.
2. Define selector control and switching topology for two initial positions, expandable to eight module positions.
3. Calculate selector source/load impedance, noise, insertion loss, isolation and switching transients. Decide whether input buffering is needed before selector.
4. Obtain and inspect the TI OPA167x model; run standalone real-op-amp tests on ±12 V.
5. Integrate and validate Twin and Bassman modules independently, preserving the ideal reference decks.
6. Add numeric CI assertions for ngspice complex gain and phase against analytical targets.
7. Validate noise gain, loop gain, phase margin, capacitive-load stability, headroom and noise.
8. Run 1% resistor / 5% capacitor corners and paired mismatch for both modules.
9. Size shared supply for simultaneous operation of all populated modules and quantify rail-mediated crosstalk.
10. Validate selector isolation, switching noise, and off-path loading in the multi-card system.
11. Resolve fixed cabinet-only target evidence and Bassman net volume/port geometry.
12. Freeze input/output contracts and only then finish card schematics, THT BOM, combined backplane, PCB, DRC and fabrication outputs.

## 7. Release truth

R1.4 records the scalable architecture decision: **central input selector first, then the selected independent cabinet module on its card**. The first card still contains Twin and Bassman, but the selector is system-level and expandable. This checkpoint does not declare any circuit or PCB fabrication-ready.
