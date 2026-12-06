# CAB FENDER — restore point R0.7 — 2026-12-06

**Branch:** `cab-fender-twin-bassman`  
**Parent HEAD before this restore commit:** `95c618b21a45d9b95115057225b7aed7d41c361e`  
**Previous restore:** `RESTORE_POINT_R0.6_2026-12-06.md`

## 1. Binding scope

Exactly two independent cabinet-simulator paths:
1. Fender Twin Reverb 2×12, Jensen C12N, open-back LF dipole reference.
2. Tweed Bassman 5F6-A 4×10, Jensen P10R, provisional vented-box LF reference.

One central shared ±12 V / 0 V PSU/backplane. Preserve separate signal paths. No microphone, room, axis, position, Marshall or other cabinet family in this work.

## 2. R0.6 baseline preserved

- The R0.4 low-frequency deck and its source files are unchanged.
- The R0.6 target vectors and seven upper-band checkpoints remain the reference inputs.
- The R0.6 PEQ centre frequencies and Q values are retained.
- The earlier analytical PEQ model was not being normalized consistently to its own 1 kHz complex response before comparison with the normalized target. Do not reuse the previous section gains/LP2 values without the corrected R0.1 re-fit.
- The Bassman enclosure remains the R0.6 **provisional vented-box** reference. Its volume/port/end correction, port velocity and excursion are still open; do not silently relabel it as a measured cabinet.

## 3. New R0.1 upper-band synthesis

Files added:
- `cabinet-simulators/CAB_FENDER_PEQ_PARALLEL_SYNTHESIS_R0.1.md`
- `cabinet-simulators/CAB_FENDER_PEQ_PARALLEL_AC_TEST_R0.1.cir`
- `cabinet-simulators/validate_peq_parallel_r01.py`

The new candidate implements four parallel MFB band-pass branches per profile, a dry/reference path, signed summing amplifier and final Sallen-Key LP2. A unity inverter supplies the dry path and negative-correction branch. The Twin requires a new splitter buffer after the R0.4 output divider; the Bassman reuses its R0.4 output buffer.

Rounded THT candidate values use 10 nF equal MFB capacitors, E96 1% resistors and 5% film capacitor candidates. No values are frozen for production.

## 4. Corrected analytical PEQ fit

The complete four-section PEQ × LP2 model is normalized to its own complex response at 1 kHz before fitting the seven R0.6 upper-band points.

- Twin re-fitted PEQ G parameters: +5.9367 / −4.9454 / +8.2394 / +3.8094; LP2 target 7.1350 kHz, Q=0.68315. RMS error to seven points: 0.048 dB; maximum 0.108 dB.
- Bassman re-fitted PEQ G parameters: +5.3931 / +7.5786 / −6.6887 / +3.8116; LP2 target 6.0325 kHz, Q=0.67326. RMS error to seven points: 0.143 dB; maximum 0.316 dB.

These remain fits to provisional chart-derived targets, not measured cabinet responses.

## 5. Rounded ideal-network result

The exact ideal equations for the rounded MFB branches, summing amplifier and Sallen-Key LP2 were evaluated at 2,001 logarithmically spaced points from 20 Hz to 20 kHz and normalized at 1 kHz.

| Metric | Twin C12N | Bassman P10R |
|---|---:|---:|
| RMS error vs corrected analytical cascade | 0.118 dB | 0.184 dB |
| Maximum absolute error | 0.333 dB | 0.618 dB |
| Frequency of maximum error | 5.291 kHz | 3.798 kHz |
| Absolute 1 kHz gain | +0.005 dB | +0.023 dB |

This is an **analytical ideal-network PASS only**. It is not an ngspice result or hardware result.

## 6. Channel count

- Twin: 10 op-amp channels total, including the preserved R0.4 LF blocks and the added splitter/inverter/four MFB/summer/LP2.
- Bassman: 10 op-amp channels total, including the preserved R0.4 LF blocks and the added inverter/four MFB/summer/LP2.
- CAB-FENDER total: 20 channels, provisionally five quad-op-amp packages.

The exact op-amp part/package, ±12 V common-mode/output swing, GBW, noise, distortion, stability, supply current and thermal performance are NOT RUN. THT PCB placement feasibility remains OPEN.

## 7. Current validation gates

- **PASS — analytical:** corrected normalized PEQ fit against the seven R0.6 upper-band points.
- **PASS — analytical:** rounded ideal MFB/summer/LP2 network, 2,001-point comparison.
- **NOT RUN:** execution of `CAB_FENDER_PEQ_PARALLEL_AC_TEST_R0.1.cir` in ngspice.
- **NOT RUN:** real op-amp macromodel on shared ±12 V rails.
- **NOT RUN:** 1% R / 5% C full-cascade corners, phase/stability, noise, THD, transient, supply and cross-branch coupling.
- **OPEN:** source/load impedance and maximum input/output signal contract.
- **OPEN:** Bassman vented-box acoustic details and excursion/port-velocity limits.
- **NOT DONE:** final schematic, full BOM, 60 × 90 mm PCB, DRC, fabrication and prototype measurements.

## 8. Next mandatory work

1. Run the new `.cir` deck in ngspice and compare its output against the analytical checker.
2. Resolve any netlist/topology discrepancies before choosing an op amp.
3. Select an exact quad op amp only after ±12 V input common-mode, output swing at the actual load, GBW/noise-gain and stability checks.
4. Run full nominal and 1% R / 5% C corner analysis for both connected paths.
5. Freeze source/load and maximum signal-level contracts; check headroom at every active output.
6. Only after these gates pass, draw the complete two-path schematic, finalize THT BOM and verify 60 × 90 mm PCB layout.

**Release truth:** neither cabinet simulator is complete or fabrication-ready. No final BOM, schematic, PCB or manufacturing release exists at R0.7.
