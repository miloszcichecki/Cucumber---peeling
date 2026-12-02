# AB763 integrated-reference checkpoint — R0.5 NFB OT-proxy investigation

**Date:** 2026-12-03  
**Repository:** `miloszcichecki/Cucumber---peeling`  
**Branch:** `main`

## Restore points

- R0.1 baseline: `docs/AB763_INTEGRATED_CHECKPOINT_2026-12-03_R0.1.md`
- R0.2 switch correction: `docs/AB763_INTEGRATED_CHECKPOINT_2026-12-03_R0.2.md`
- R0.4 integrated functional baseline: `docs/AB763_INTEGRATED_CHECKPOINT_2026-12-03_R0.4.md`
- R0.4 pre-OT-proxy restore branch: `restore/AB763-R0.4-pre-OT-proxy-20261203`
- R0.7 OT-proxy restore branch: `restore/AB763-R0.7-hammond-proxy-test-20261203`
- Current canonical integrated decks:
  - `circuits/AB763_FACTORY_REFERENCE_FULL_R0.4_NORMAL.cir`
  - `circuits/AB763_FACTORY_REFERENCE_FULL_R0.4_VIBRATO.cir`
- Current NFB decks:
  - `tests/AB763_NFB_RETURN_RATIO_R0.4.cir`
  - `tests/AB763_NFB_RETURN_RATIO_REVERSED_R0.4.cir`
  - `tests/AB763_NFB_RETURN_RATIO_K0995_R0.5.cir`
  - `tests/AB763_NFB_RETURN_RATIO_K0990_R0.6.cir`
  - `tests/AB763_NFB_RETURN_RATIO_HAMMOND_1760W_PROXY_R0.7.cir`

## Established integrated baseline

R0.4 is the first successful complete-path integrated transient reference. The R0.4 checkpoint records both channels, reverb send/return, self-running optical tremolo, heater, HT, bias, PI, 4×6L6GC output stage, TR3 and frequency-dependent two-driver load. The verified run and operating-point values are recorded in R0.4 above; these remain model results, not hardware measurements.

## NFB return-ratio findings

The factory-dot transformer polarity gives the negative-feedback sign; the reversed-secondary deck gives the opposite sign. The measured series-injection return ratio uses:
`V_TEST = V(OUT_HOT)-V(NFB_SRC)` and `T = -V(OUT_HOT)/V_TEST`.

Using the exported ngspice data and log tables from successful run 73:
| OT coupling test | Unity crossing 1 | PM 1 | Unity crossing 2 | PM 2 | Minimum GM |
|---|---:|---:|---:|---:|---:|
| R0.4, k=0.999 | 98.321 kHz | −7.95° | 453.160 kHz | −90.81° | 0.241 dB |
| R0.5, k=0.995 | 87.455 kHz | −10.19° | 348.250 kHz | −122.42° | −0.275 dB |
| R0.6, k=0.990 | 87.278 kHz | −14.78° | 262.459 kHz | −110.33° | −0.319 dB |

Phase-crossing gain margins for the k=0.995 test are approximately −2.03 dB at 129.55 Hz, −5.21 dB at 200.11 Hz, and −0.275 dB at 21.79 kHz. For k=0.990 they are approximately −2.03 dB at 129.52 Hz, −5.23 dB at 200.48 Hz, and −0.319 dB at 18.37 kHz.

**Interpretation:** changing ideal coupling to k=0.995 or 0.990 does not establish stability; it worsens the measured minimum margins. These tests are sensitivity points only, not a physical assertion about the factory 125A29A. NFB stability remains **OPEN / NOT PASS**.

## TR3 replacement proxy test

R1.37 documents published Hammond 1760W replacement-transformer parameters as a bounded proxy only. It is not original Fender 125A29A factory data. R0.7 translates the published 4.55 H primary inductance, 1.28 mH short-circuit primary leakage, 14.44/13.24 Ω primary half-winding DCR, 11.46 mH 4 Ω secondary inductance and 0.110 Ω secondary DCR into a coupled-inductor test.

The R0.7 deck was added to the canonical ngspice workflow. **Its run result is pending** at this checkpoint; do not infer a stability result until the workflow artifact is inspected.

## Still open

1. Read and calculate the R0.7 Hammond proxy return-ratio margins; compare against the C12N load and existing K-corners.
2. Add justified OT distributed-capacitance and core-loss sensitivity only where a measured/manufacturer bound exists; otherwise label as exploratory.
3. Sweep tremolo Speed and Intensity endpoints and LDR/neon production corners.
4. Validate reverb transformer/tank response and decay against measured or selected-component data.
5. Sweep the C12N candidate and alternative Oxford/JBL speaker loads; close EXT SPKR jack normalled logic.
6. Add output-tube grid-current conduction; validate clipping, blocking, full-power behavior and recovery.
7. Run production/temperature corners for tube, transformer, passive tolerances, HT/bias and loads.
8. Only after these gates pass, freeze the final complete model, BOM, schematic and PCB.

**Status:** R0.4 complete-path integration is confirmed; quantitative NFB stability is not. R0.7 is the next evidence-driven OT model check, not a final amplifier PASS.
