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

## NFB return-ratio findings — corrected and impedance-checked

The earlier R0.4/R0.5 first-pass return-ratio values are withdrawn. The old expression `-V(OUT_HOT)/V_TEST` is not the Middlebrook return ratio.

The canonical R0.6 tests use `T_v=V_Y/V_X=-V(NFB_SRC)/V(OUT_HOT)`, with the exact correction `T=(T_v-r)/(1+r)`, `r=Z_2/Z_1`. The R0.7 impedance test measures `Z_2` and `Z_1` independently at the series-injection plane. Full details are in `sources/AB763_CFD_NFB_MIDDLEBROOK_VALIDATION_R1.39.md`.

**Quick run 117** (ngspice 45.2; artifact `15670179337`) with calibrated 1750W per-half coupling `Kps=0.9997981` produced:
- factory-dot corrected minimum phase margin ≈**39.1°**;
- corrected gain margin ≈**+31.0 dB**;
- reversed-secondary control: gain margin ≈**−39.65 dB** at ≈11.67 Hz and ≈**−28.88 dB** at ≈4.38 MHz, confirming the wrong feedback sign.

**Quick run 121** (artifact `15672040400`) measured the injection impedances. At the factory unity/phase crossings, `|Z2/Z1|` is approximately 0.0033–0.0223; the complex Middlebrook correction is applied. The simple voltage-injection approximation is not extended to 10 MHz where the ratio rises to ≈0.115.

The 1750W proxy open/short tests confirm:
- primary open-circuit inductance ≈2.499875 H;
- turns ratio ≈22.3641:1, consistent with nominal 2k:4 ohm;
- short-circuit primary leakage ≈1.309956 mH, matching the published 1.31 mH target.

**Baseline proxy NFB gate: PASS** for the factory-dot orientation, calibrated 1750W proxy and C12N-derived load. Exact 125A29A winding/capacitance, speaker alternatives and production/load corners remain open; this is not the final overall Twin Reverb PASS.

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
