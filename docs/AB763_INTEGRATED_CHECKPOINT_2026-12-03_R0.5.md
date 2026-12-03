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

## NFB return-ratio findings — corrected method

The earlier R0.4/R0.5 first-pass return-ratio values in previous checkpoint revisions are withdrawn. The old expression `-V(OUT_HOT)/V_TEST` is not the Middlebrook return ratio.

The canonical R0.6 tests now use:
`T = V_Y/V_X = -V(NFB_SRC)/V(OUT_HOT)`, with `V_Z=V_X+V_Y=V(OUT_HOT)-V(NFB_SRC)`. The factory C-FD TR3 dot polarity is encoded in R0.6; the reversed-secondary deck is retained as a positive-feedback control.

**Preliminary run 109** (ngspice 45.2; artifact id `15670128081`) used the then-current per-half coupling coefficient 0.9998231. It produced:
- factory-dot R0.6 minimum phase margin ≈39.32° (unity crossing ≈176.83 Hz); gain margin ≈29.45 dB (phase-180 crossing ≈42.33 kHz);
- reversed-secondary control: gain margin ≈−39.67 dB at ≈11.66 Hz and ≈−29.25 dB at ≈4.61 MHz, consistent with the wrong feedback sign;
- 1750W transformer open-circuit ratio ≈22.3635:1 and primary inductance ≈2.499875 H;
- short-circuit leakage measured only ≈1.185 mH, below the Hammond 1750W published 1.31 mH target.

The last result exposed a per-half/effective-coupling confusion. The 1750W three-winding matrix requires **per-half** `Kps=0.9997981` with `Kpp=-0.9999`; the effective full-primary-to-secondary coupling is ≈0.9998231. All R0.5/R0.6 1750W decks have now been corrected to the per-half value. The 1760W R0.7/R0.8 decks use per-half `Kps=0.99983549` and `0.99983617`, respectively. The corrected quick-test rerun is pending.

Do not use the preliminary run-109 margins as final. NFB stability remains **OPEN** until the corrected leakage-calibrated R0.6/R0.7/R0.8 artifacts are inspected and the voltage-injection impedance condition is checked over the reported frequency range.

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
