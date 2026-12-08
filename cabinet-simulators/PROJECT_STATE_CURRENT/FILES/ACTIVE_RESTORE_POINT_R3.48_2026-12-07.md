# ACTIVE RESTORE POINT R3.48 — 2026-12-07

Repository: `miloszcichecki/Cucumber---peeling`  
Branch: `cab-fender-twin-bassman`  
Baseline: R3.47

## Work added after R3.47

### SM57 source-level transient test
New files:
- `microphone/SM57_SOURCE_LEVEL_SWEEP_R0.1.cir`
- `microphone/SM57_SOURCE_LEVEL_SWEEP_R0.1.md`

The deck contains six independent 1 kHz transient source cases (94/100/110/120/130/140 dB SPL-equivalent) using nominal -56 dBV/Pa sensitivity, 310 Ω series output impedance and 100 kΩ receiving load. It measures RMS over the final two sine cycles and the 140 dB peak.

This is a Thevenin source/interface check only. It is not a physical capsule model, acoustic SPL guarantee, maximum-SPL specification, or active filter validation. The deck has been committed but not executed in ngspice in this environment; its runtime result remains OPEN.

## PCB status — unchanged
The CAB-FENDER and MAINBOARD CAD sources remain provisional and unrouted:
- CAB-FENDER: 112 manifest rows, area-packed placement, generic 2×8 connector placeholder, stored placement DRC diagnostics show silk-related violations.
- MAINBOARD: 20 provisional footprints, guessed 805 socket and selector harness footprints, 55 unconnected pads on the unrouted placement.
- No complete schematics, copper routing, ERC, fabrication DRC, drill files, or toner-transfer artwork.

Do not use the existing placement outputs for fabrication.

## Next actions
1. Run the new SM57 source-level deck in ngspice and compare measured RMS to analytical Thevenin values.
2. Select a practical active-filter topology for the two SM57 peaking sections and HP/LP stages, then simulate using the actual selected op-amp macromodel on ±12 V.
3. Replace CAB-FENDER area packing with deliberate signal-flow placement; do not route until 805 16P contact geometry, board thickness and tail map are confirmed.
4. Freeze MAINBOARD 805 connectors and 2P8T selector part/pin map before schematic/routing.
