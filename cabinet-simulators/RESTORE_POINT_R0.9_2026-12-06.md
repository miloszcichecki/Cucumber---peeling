# CAB FENDER — restore point R0.9 — 2026-12-06

**Branch:** `cab-fender-twin-bassman`  
**Parent HEAD before this restore commit:** `ac9c99820dfb34d50cf75d7e8ed56ea1d7b8481a`  
**Previous restore:** `RESTORE_POINT_R0.8_2026-12-06.md`

## 1. Binding scope

Exactly two independent cabinet-simulator paths:
1. Fender Twin Reverb 2×12, Jensen C12N, open-back LF dipole reference.
2. Tweed Bassman 5F6-A 4×10, Jensen P10R, provisional vented-box LF reference.

One central shared ±12 V / 0 V PSU/backplane. No microphone, room, axis, position, Marshall or other cabinet family.

## 2. Current upper-band implementation candidate

- R0.4 low-frequency networks remain unchanged.
- R0.6 upper-band points and PEQ centre/Q feature locations remain the reference basis.
- R0.7 corrected the PEQ cascade's 1 kHz normalization and introduced a parallel MFB/dry-path/summer/LP2 realization.
- The 2,001-point ideal-network checker passes its analytical gates.
- The combined ngspice deck and the GitHub Actions workflow are present, but no Actions execution result has been observed. SPICE is therefore still NOT RUN / NOT VERIFIED.

Files:
- `CAB_FENDER_PEQ_PARALLEL_SYNTHESIS_R0.1.md`
- `CAB_FENDER_PEQ_PARALLEL_AC_TEST_R0.1.cir`
- `validate_peq_parallel_r01.py`
- `.github/workflows/cab-fender-peq-r01.yml`

## 3. Rounded ideal-network result

| Metric | Twin C12N | Bassman P10R |
|---|---:|---:|
| RMS error vs corrected analytical cascade | 0.118 dB | 0.184 dB |
| Maximum absolute error | 0.333 dB | 0.618 dB |
| Frequency of maximum error | 5.291 kHz | 3.798 kHz |
| Absolute 1 kHz gain | +0.005 dB | +0.023 dB |

The complete PEQ model is normalized to its own complex response at 1 kHz before comparing with the normalized R0.6 target points.

## 4. Conditional +4 dBu stress estimate

+4 dBu = 1.228 Vrms = 1.737 Vpk. It remains a provisional stress case, not a confirmed rack input specification.

Ideal upper-band estimate:
- Twin final output peak: approximately 2.56 Vpk.
- Bassman final output peak: approximately 2.23 Vpk.
- Maximum MFB branch output: approximately 1.78 Vpk Twin / 1.75 Vpk Bassman.
- Maximum summer output before LP2: approximately 1.78 Vpk Twin / 1.56 Vpk Bassman.

These estimates assume the LF path delivers approximately the 1 kHz reference level to the upper-band network. They are not real-op-amp headroom results and do not establish clipping margin.

## 5. Channel budget

- Twin: 10 op-amp channels including R0.4 LF blocks.
- Bassman: 10 op-amp channels including R0.4 LF blocks.
- Total: 20 channels, provisionally five quad-op-amp packages.

No exact op-amp part is selected. ±12 V common-mode/output swing, GBW, noise, distortion, stability, supply current, thermal and package checks remain open. PCB fit is not verified.

## 6. Status

- **PASS — analytical ideal-network:** corrected PEQ model and rounded parallel MFB/summer/LP2 transfer equations.
- **NOT RUN / NOT VERIFIED:** ngspice deck execution and remote Actions result.
- **NOT RUN:** real op-amp macromodel and ±12 V rail checks.
- **NOT RUN:** full tolerance corners, phase/stability, noise, THD, transient, source/load and cross-branch coupling.
- **OPEN:** binding maximum input/output level and load contract.
- **OPEN:** Bassman ported enclosure volume, port/end correction, port velocity and excursion.
- **NOT DONE:** final schematic, full THT BOM, 60 × 90 mm PCB, DRC, manufacturing package and prototype measurement.

## 7. Next mandatory tasks

1. Obtain and inspect a real ngspice run of the combined deck; reconcile every selected-point result with the analytical checker.
2. Select an exact quad op amp only after the actual source/load and maximum signal contract are fixed.
3. Validate common-mode, output swing, GBW/noise gain, phase margin, capacitive-load stability, slew, noise and distortion on shared ±12 V rails.
4. Run 1% R / 5% C corners and paired-channel mismatch.
5. Close the Bassman enclosure/port model.
6. Only after these gates pass, complete the two-path schematic, BOM, 60 × 90 mm PCB and manufacturing files.

**Release truth:** neither cabinet simulator is complete or fabrication-ready. No final BOM, schematic, PCB or manufacturing release exists at R0.9.
