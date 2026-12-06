# CAB FENDER — restore point R1.3 — 2026-12-06

**Branch:** `cab-fender-twin-bassman`  
**Parent:** R1.2 (`daa056ceadb895965c921f44109beee0bf6a439e`)  
**Current architecture:** one physical PCB, two independent cabinet-simulator modules, one shared PSU, one post-module selector.

## 1. Binding physical architecture

There is exactly **one PCB** containing both cabinet-simulator modules:

- Module A — Fender Twin Reverb 2×12, two Jensen C12N, open/semi-open cabinet-only response.
- Module B — Tweed Bassman 5F6-A 4×10, four Jensen P10R, cabinet-only response.

This is not two separate cabinet PCBs.

## 2. Shared elements allowed / intended

- One power input and one shared ±12 V / 0 V supply distribution, sized for both modules operating simultaneously.
- Shared ground/reference plane with deliberate return-current layout.
- One common input connector.
- Common input protection and, subject to loading/headroom/crosstalk verification, one high-impedance input buffer feeding both modules in parallel.
- Shared mechanical mounting, PCB substrate, connectors where appropriate, and common output connector after selection.

Any common input buffer must not become a shared frequency-shaping stage. Its bandwidth and headroom must cover both paths without colouring them.

## 3. Elements that must remain separate

Every Twin and Bassman frequency-shaping stage and all of its components remain dedicated to that module:
- all HP/LP/MFB/Sallen-Key/PEQ filters;
- all gain-setting and feedback networks;
- compensation and stability components;
- module-specific level trims/calibration elements.

The two paths may be active at the same time internally. Their outputs are not summed.

## 4. Output selection and microphone-board boundary

Each cabinet module has its own line-level output. A two-position selector marked **TWIN / BASSMAN** is located after both independent filter chains.

The selector routes exactly one selected cabinet output to one common line-level output connector. That connector feeds a physically separate microphone-simulator board. The unselected path must not load or contaminate the selected path.

The selector may be a mechanical switch or a low-distortion analogue switch/relay. Select only after testing on-resistance, distortion, noise, switching pops/clicks, isolation, power-off behaviour and signal-level limits.

Microphone simulation remains entirely outside this PCB. The same microphone-simulator set and identical controls are shared downstream for either selected cabinet. No microphone, placement, polar-pattern, proximity or room response is part of either cabinet module.

## 5. Signal flow

`Input → shared protection → (optional common unity buffer) →┬→ Twin-only filters ─────┐`
`                                                           └→ Bassman-only filters ──┴→ TWIN/BASSMAN selector → line output → separate common microphone-simulator PCB`

The selector is after both cabinet paths. Do not put the selector before a shared filter chain: the two cabinet filter chains remain independently implemented and independently testable.

## 6. Power and layout requirements

- Shared ±12 V / 0 V rails; no 9 V virtual-ground architecture.
- Size supply for both modules' simultaneous worst-case quiescent and dynamic current, plus margin.
- Local decoupling at each active device and local rail filtering where needed.
- Layout separate analogue return currents and keep Twin/Bassman filter nodes isolated.
- Measure shared-rail modulation, inter-module crosstalk with both paths active, selector isolation and selected-output response.
- Preferred THT passives; SOIC op amps only on preassembled THT adapters.
- 60 × 90 mm is the current target envelope, not yet validated against placement/routing/thermal constraints.

## 7. Preserved engineering status

- Driver-array impedance R0.2: ngspice 45.2 PASS against analytical values for both arrays at 100 Hz, 1 kHz and 10 kHz.
- Ideal parallel-MFB analytical check: 2,001 points, PASS under declared error limits.
- Corrected R0.2 upper-band deck execution: GitHub Actions run 47706493847 SUCCESS; ideal op amps only. Numeric measured-vector comparison is still not implemented.
- Low-frequency R0.4 network: analytical ideal-op-amp reconciliation exists; real-op-amp and full-band validation remain open.
- Bassman net volume/slot geometry remain provisional. 75.4 L and 80 Hz are screening assumptions, not confirmed cabinet construction data.
- OPA1679IDR is only a candidate. TI OPA167x PSpice/TINA archive has not yet been downloaded, inspected or validated in ngspice.
- Neither cabinet path is complete or fabrication-ready. No final BOM/PCB release.

## 8. Next mandatory engineering sequence

1. Obtain and inspect the TI OPA167x PSpice/TINA archive; record subcircuit name, pin order, supported supply pins, behavioural elements, compatibility and source checksum.
2. Run standalone OPA1679 tests on ±12 V: DC operating point, supply current, follower, inverter, gain, AC response, output swing, transient slew/clipping/recovery.
3. Build separate full Twin and Bassman integration decks using the validated macro-model; retain ideal reference decks immutable.
4. Add numeric CI assertions for ngspice complex gain and phase against analytical targets.
5. Check noise gain, loop gain, phase margin, capacitive-load stability, headroom and noise for every active topology.
6. Run 1% resistor / 5% capacitor corners and paired mismatch for each module.
7. Size shared supply for simultaneous operation and quantify rail modulation/crosstalk between modules.
8. Design and validate post-filter TWIN/BASSMAN output selector; confirm off-path isolation, output loading and switching noise.
9. Resolve fixed cabinet-only target evidence and Bassman net volume/port geometry. No microphone/axis/room terms.
10. Freeze common input and selected line-output contracts, levels, source/load, connectors and maximum unclipped signal.
11. Complete one combined PCB placement/routing/DRC and THT BOM only after both modules pass.

## 9. Release truth

R1.3 corrects the physical architecture: **one PCB with two independent cabinet modules, one shared supply and a selector after the two paths**. It is an architecture checkpoint, not a finished or fabrication-ready design.
