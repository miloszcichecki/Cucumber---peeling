# CAB FENDER — restore point R1.2 — 2026-12-06

**Branch:** `cab-fender-twin-bassman`  
**Parent:** R1.1 (`a8280686f194fe7e8bb979ea2cc62c471f4c741a`)  
**Scope:** two independent cabinet-only analogue simulator paths. Microphone simulation is a separate module/board.

## 1. Binding architecture clarification

The user explicitly confirmed that these boards simulate only the two speaker cabinets. They do not simulate microphones.

- CAB-F1: Fender Twin Reverb 2×12, two Jensen C12N, open/semi-open cabinet.
- CAB-F2: Tweed Bassman 5F6-A 4×10, four Jensen P10R, enclosure/cabinet response.
- Separate future microphone-simulator module: one common microphone-model set and identical control scheme, usable after either cabinet path.
- No microphone frequency response, polar pattern, angle, axis, distance, placement, proximity effect, room or reverberation on either cabinet board.
- Do not embed microphone coloration in the cabinet EQ.
- Each cabinet path has a fixed, documented mono cabinet-only target. Do not claim a single mono filter reproduces all spatial positions of a multi-driver cabinet.

## 2. New and updated files

- Added `cabinet-simulators/CABINET_ONLY_SCOPE_AND_INTERFACE_R1.2.md` — binding scope, exclusions and interface contract.
- Updated `cabinet-simulators/ACOUSTIC_RESPONSE_SOURCE_REVIEW_R0.1.md` — removed the previous microphone/listening-axis-dependent spatial-summation task; replaced it with a fixed mono cabinet-only target requirement.
- R1.1 correction retained: Twin splitter ideal VCVS gain is 1 in the separate R0.2 deck; historical R0.1 remains unchanged.

## 3. Power and board architecture retained

- One shared central ±12 V / 0 V power/backplane is permitted, with separate Twin and Bassman signal paths.
- Preferred THT passives; SOIC op amps only on preassembled THT adapters.
- 60 × 90 mm board envelope remains a target, not a released PCB dimension.
- Microphone module is not a dependency for completion or validation of either cabinet board.

## 4. Existing validation and limits

- Driver-array impedance R0.2: ngspice 45.2 PASS against analytical values for both arrays at 100 Hz, 1 kHz and 10 kHz.
- Ideal parallel-MFB analytical check: 2,001 points, PASS under its declared error limits.
- Corrected R0.2 upper-band deck execution: GitHub Actions run 47706493847 SUCCESS; ideal op amps only. Numeric measured-vector comparison is still not implemented.
- Low-frequency R0.4 network: analytical ideal-op-amp reconciliation exists; real op-amp and full-band validation remain open.
- Bassman net volume/slot geometry remain provisional. 75.4 L and 80 Hz are screening assumptions, not confirmed cabinet construction data.
- OPA1679IDR is only a candidate. TI currently lists the OPA167x PSpice model SBOMAC3E (Rev. E) and TINA model SBOMAC5D (Rev. D), but the archive has not yet been downloaded, inspected, or validated in ngspice. Do not claim model compatibility.
- Neither cabinet path is complete or fabrication-ready. No final BOM/PCB release.

## 5. Next mandatory engineering sequence

1. Obtain and inspect the TI OPA167x PSpice/TINA archive: identify model subcircuit name, pin order, supported supply pins, behavioural elements, and compatibility requirements. Preserve original source archive and checksum when obtained.
2. Standalone OPA1679 tests on ±12 V: DC operating point, supply current, follower, inverter, gain, AC open/closed-loop behaviour, output swing, transient slew/clipping/recovery.
3. Build a separate R0.3 full Twin/Bassman integration deck replacing ideal op amps with the validated macromodel; retain R0.2 ideal reference immutable.
4. Add numeric CI assertions for ngspice complex gain and phase against the analytical ideal reference.
5. Check noise gain, loop gain, phase margin, capacitive-load stability, headroom and noise for every active topology.
6. Run 1% resistor / 5% capacitor corners and paired mismatch; quantify supply-mediated crosstalk while preserving independent signal paths.
7. Resolve fixed cabinet-only target evidence and Bassman net volume/port geometry. No microphone/axis/room terms.
8. Freeze line input/output level, source/load, connectors and maximum unclipped signal.
9. Only after all gates pass, complete separate signal-path schematics, THT BOM, PCB, DRC and fabrication outputs.

## 6. Release truth

R1.2 is an architecture clarification and restore checkpoint. It does not declare either cabinet simulator finished, does not validate OPA1679 in ngspice, and does not authorize fabrication.
