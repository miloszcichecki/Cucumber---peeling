# AB763 integrated-reference checkpoint — R0.4 functional integration

**Checkpoint date:** 2026-12-03  
**Repository:** miloszcichecki/Cucumber---peeling  
**Branch:** main  
**Checkpoint commit before this document:** 9fba7a62e22cabca4d2c95d8f6bf819ce77c26dc

## Restore points

1. **R0.1 baseline:** `docs/AB763_INTEGRATED_CHECKPOINT_2026-12-03_R0.1.md`; preserve `circuits/AB763_FACTORY_REFERENCE_FULL_R0.1.cir`.
2. **R0.2 switch correction:** `docs/AB763_INTEGRATED_CHECKPOINT_2026-12-03_R0.2.md`; preserve both R0.2 Normal/Vibrato decks.
3. **R0.4 current canonical integrated decks:**
   - `circuits/AB763_FACTORY_REFERENCE_FULL_R0.4_NORMAL.cir`
   - `circuits/AB763_FACTORY_REFERENCE_FULL_R0.4_VIBRATO.cir)
4. **R0.4 NFB tests:**
   - `tests/AB763_NFB_RETURN_RATIO_R0.4.cir`
   - `tests/AB763_NFB_RETURN_RATIO_REVERSED_R0.4.cir)
   - transformer-coupling corners `tests/AB763_NFB_RETURN_RATIO_K0995_R0.5.cir` and `tests/AB763_NFB_RETURN_RATIO_K0990_R0.6.cir`
5. **Source closure records:** R1.34 (heater/bias/NFB), R1.35 (per-socket heater/bias), R1.36 (V5 oscillator/neon/LDR), R1.25 (speaker interface/load).

## Verified integrated run

**Workflow run 71:** id `46996075177`, commit `b0052623a32596b6153669d88c9cbf1ab96770cf`, conclusion **success**.  
**Artifact:** `ab763-ngspice-results`, id `15665713931`, SHA-256 `e8a2c090c3d60d677a7413b8be8ff0832303f9c2a516e23cdcc5c101cc720c08`.  
ngspice 45.2 executed both 3.0 s full-integrated decks (Normal and Vibrato) and emitted the transient/diagnostic datasets.

### Settled operating point (2.8–3.0 s)

| Quantity | Normal deck | Vibrato deck |
|---|---:|---:|
| Reservoir node A | 456.52 V | 456.29 V |
| B+ node B | 455.74 V | 455.49 V |
| B+ node C | 443.46 V | 443.22 V |
| B+ node D | 405.82 V | 405.61 V |
| Adjusted 6L6 grid-bias bus | −52.02 V | −52.02 V |
| Heater voltage | 6.289 V RMS | 6.289 V RMS |
| Heater current | 5.529 A RMS | 5.529 A RMS |
| Speaker output | 0.223 V RMS | 1.658 V RMS |

The bias branch currents settle to approximately −0.12 µA and +0.45 µA. The two output-pair grid averages are approximately −52.00 V and −52.12 V, a 0.12 V difference after settling.

### Output quartet

Per 6L6GC in the settled window:
- plate current: approximately 28.7–29.0 mA;
- screen current: approximately 0.76–0.81 mA;
- plate dissipation: approximately 13.0 W;
- screen dissipation: approximately 0.35–0.37 W;
- cathode current: approximately 29.5–29.9 mA.

These are results of the imported behavioural 6L6GC model and the R0.4 OT/load surrogates, not physical measurements. The R0.4 deck inserts 1 Ω plate-sense resistors for individual current calculation; their voltage drop is negligible at the measured idle current.

### Tremolo

- Oscillator frequency at the 50% Speed test point: **4.371 Hz**.
- V5A grid range: approximately **−13.68 V to +10.03 V**.
- Lamp-state range: approximately **0.000 to 0.987**.
- Neon current: approximately **0.392 mA RMS**.
- LDR resistance: approximately **66.3 kΩ minimum to 3.18 MΩ maximum**, average ≈1.76 MΩ with the asymmetric CdS surrogate (5 ms light attack / 100 ms dark recovery).
- Speaker-output envelope component near 4.5 Hz: approximately **9.2% peak-to-peak** with Vibrato input and **0.57% peak-to-peak** with Normal input. The Normal path is effectively unmodulated compared with the Vibrato path.

The V5 oscillator and optical modulation now run in the integrated model. Speed-endpoint sweep, Intensity sweep and production roach/LDR characterization remain open.

### Reverb

With a 10 mV-peak 1 kHz Vibrato input:
- tank-port current ≈2.79 mA RMS;
- tank output ≈5.87 mV RMS;
- V4A recovery-grid signal ≈5.74 mV RMS.

The Normal-only test produces only ≈0.65 mV RMS at the tank output (residual/cross-coupling), consistent with the Normal channel bypassing the reverb send. The external tank remains a three-mode behavioural surrogate; exact spring tank, TR4 winding data and measured decay/transfer response remain unvalidated.

## Speaker load model

R0.4 uses two Jensen C12N 8 Ω reference proxies in parallel, nominal 4 Ω:
- Re=6.05 Ω, Le=0.9 mH;
- published Fs=113 Hz, Mms=29.9 g, Cms=66 µm/N, Bl=10.46 Tm, Qms=7.52, Qes=1.18, Qts=1.02, R_ES=42.5 Ω;
- equivalent parallel motional RLC: R=42.5 Ω, L=7.221 mH, C=273.28 µF;
- Qms/Qes cross-check gives Rmot≈38.8 Ω.

This is a documented reference-speaker candidate, not an assertion that the factory C-FD cabinet always contained C12N drivers. Oxford/JBL variants and the exact factory speaker part remain open.

## Critical later correction: TR3 ratio

R1.38 identified that the R0.4 TR3 surrogate used an incorrect 4.2 kΩ:4 Ω / 10 H-per-half transformer. Replacement cross-checks for Fender 125A29A point to approximately 2 kΩ:4 Ω. Therefore R0.4 output voltage/gain/power transfer and its quantitative NFB margins are historical only and **must not be used as final results**. The heater, HT, bias and V5 oscillator/LDR local behaviour remain useful baseline checks. R0.5 uses the corrected replacement-derived TR3 model defined in `sources/AB763_CFD_TR3_125A29A_IMPEDANCE_AND_MODEL_CORRECTION_R1.38.md`.

## NFB stability — R0.4 margins withdrawn

R0.4 series-injection return ratio also used an incorrect extraction (`-V(OUT_HOT)/V_TEST`) and is withdrawn independently of the transformer correction. R0.6 uses the Middlebrook two-node voltage-injection ratio:
`T = V_Y/V_X = -V(NFB_SRC)/V(OUT_HOT)`, with `V_Z = V_X + V_Y = V(OUT_HOT)-V(NFB_SRC)`. The older `-V(OUT_HOT)/V_TEST` extraction is not the return ratio and is withdrawn.

With the old R0.4 TR3 ratio, the tests produced high-frequency negative phase margins. Those numerical margins are now **withdrawn**, because the transformer ratio and magnetizing inductance were wrong. The factory dot/lead mapping has been re-traced in R1.38 and is encoded in the corrected R0.5/R0.6 decks. The latest R0.6 run must be inspected for the actual factory-polarity and reversed-polarity return-ratio results before assigning a stability PASS/FAIL. The voltage-injection approximation also depends on the output-side impedance being sufficiently low relative to the feedback-side impedance; do not extend the result beyond that verified frequency range. R0.5 must use the 2 kΩ:4 Ω replacement-derived TR3 model and verify its turns ratio, primary inductance, leakage and winding DCR first.

## Remaining work

1. Read the K=0.995 / K=0.990 NFB results; choose a defensible TR3 parasitic model and re-run stability.
2. Sweep Speed and Intensity, verify 4–12 Hz endpoints and tremolo depth corners.
3. Validate reverb transformer/tank transfer, frequency response, decay and cable loading against a selected tank or measured data.
4. Sweep the C12N candidate load and alternative Oxford/JBL speaker variants; confirm EXT SPKR jack normalled logic.
5. Add grid-current conduction and validate clipping/full-power behavior; the imported tube models do not include grid current.
6. Run temperature/production corners for tube, transformer, passive tolerances, HT/bias and load.
7. Only then issue a final complete-model PASS and freeze the final BOM/netlist/schematic/PCB baseline.

## Status

R0.4 is the first successful full-path integrated transient reference with both channels, reverb send/return, self-running tremolo, heater, HT, bias, PI, 4×6L6GC output stage, a provisional TR3 model and a frequency-dependent two-driver load. It is **functionally integrated but not yet a final validated Twin Reverb model**. The R0.4 TR3 ratio was later corrected in R1.38; output transfer, NFB margins and full-power results must be regenerated in R0.5.
