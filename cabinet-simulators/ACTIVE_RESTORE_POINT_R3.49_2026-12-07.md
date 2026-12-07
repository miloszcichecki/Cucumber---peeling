# ACTIVE RESTORE POINT R3.49 — 2026-12-07

Repository: `miloszcichecki/Cucumber---peeling`  
Branch: `cab-fender-twin-bassman`  
Previous checkpoint: R3.48  
Baseline HEAD before this checkpoint: `b1a824d1d445c8faa4cc7f631bc8067b656289f5`

## New work committed

### 1. SM57 source-level test reference values
- `microphone/SM57_SOURCE_LEVEL_SWEEP_EXPECTED_VALUES_R0.1.md`
- Corrected exact 100 kΩ / 310 Ω loading ratio to 0.99690958.
- Includes open-circuit RMS, loaded RMS and loaded peak values for 94–140 dB SPL-equivalent test cases.
- `microphone/validate_sm57_source_sweep.py` checks the .cir constants and independently computes the Thevenin reference levels.

Analytical regression was executed in the current Python environment and passed:
- load ratio 0.99690958;
- 140 dB loaded level approximately 315.2505 mV RMS / 445.8315 mV peak;
- 10 kΩ alternate load ratio approximately 0.9699321.

Important: this was an analytical Python regression, NOT an ngspice execution. The .cir transient deck remains unexecuted here. Do not mark SPICE validation PASS.

### 2. HONGQIWEI 805 16P mechanical evidence
- `pcb/HONGQIWEI_805_16P_MECHANICAL_EVIDENCE_R0.1.md`
- Seller listings support only provisional envelope values: 53 × 8.7 × 16.3 mm body, 46 mm mounting-hole spacing, 3.96 mm pitch.
- They do not establish PCB thickness, edge finger geometry, tail layout, physical numbering/orientation or exact orderable manufacturer part.
- Therefore connector footprints remain placeholders; no final routing or fabrication output is authorized.

## PCB state — still not a production release

- CAB-FENDER daughtercard: area-packed provisional placement; 0 tracks; connector placeholder; no schematic/ERC/routing/fabrication release.
- MAINBOARD: provisional placements; guessed 805 socket and selector harness geometry; no confirmed mechanical or selector pin maps; no routing/ERC/fabrication release.
- KiCad CLI, pcbnew and ngspice are not installed in the current execution container. No claim is made that GitHub Actions ran; no workflow run or commit status was returned for the preceding checkpoint.

## Next engineering actions

1. Obtain a manufacturer drawing or physical sample for the exact 805 16P socket; then make a verified 1:1 connector coupon.
2. Build the first realizable SM57 active filter circuit on ±12 V using an actual selected op-amp macromodel; validate AC response, loading, headroom and component corners.
3. Execute both source-level and active-filter decks in ngspice when an execution environment is available.
4. Replace CAB-FENDER arbitrary packing with explicit functional-zone placement, then route only after the connector mechanical gate is closed.
5. Freeze the MAINBOARD selector part and physical contact map before schematic capture and routing.

No PCB production files are claimed complete in this checkpoint.
