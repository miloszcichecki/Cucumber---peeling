# AB763 TR3 125A29A impedance and winding-model correction — R1.38

**Date:** 2026-12-03  
**Primary authority:** Fender AB763 C-FD schematic identifies TR3 as 125A29A and the speaker system as 4 Ω. It does not print the complete primary impedance, DCR, leakage inductance or winding capacitance.  
**Supplementary replacement evidence:** Hammond 1750W is documented as a 100 W, 2 kΩ plate-to-plate / 4 Ω secondary replacement for Fender 125A29A; published replacement data give 2.50 H primary inductance, 1.31 mH primary leakage at 1 kHz short-circuit, 22.8 Ω primary DCR and 0.410 Ω secondary DCR. Tube Amp Doctor's 125A29A replacement listing independently states approximately 2 kΩ primary impedance. These are replacement specifications, not measurements of an original Fender transformer.

## 1. Correction to R0.1–R0.4

The earlier R0.1–R0.4 model used:
- 4.2 kΩ:4 Ω nominal plate-to-plate ratio;
- 10 H per primary half (≈40 H full primary);
- 38 mH secondary;
- 30 Ω per primary half;
- 0.2 Ω secondary.

This parameter set is **withdrawn as the canonical 125A29A reference**. It represents an approximately 4.2 kΩ:4 Ω transformer and does not agree with the documented 2 kΩ:4 Ω replacement cross-check for the four-6L6 Twin output stage.

Consequences:
- R0.4 output voltage/gain and power-transfer results are not final and must be re-run.
- R0.3/R0.4 NFB phase/gain margins are historical results only; the wrong transformer ratio and inductance invalidate them as final stability evidence.
- R0.4 oscillator frequency, lamp state and LDR behaviour are local V5 results and remain useful; they do not depend materially on TR3 ratio.
- R0.4 heater, HT and bias operating-point measurements remain useful baseline checks, but the output-stage AC operating point and signal power must be rechecked with the corrected OT.

## 2. R0.5 replacement-derived TR3 surrogate

Use the following initial model, clearly labelled as a replacement-derived proxy:
- primary plate-to-plate impedance: **2.0 kΩ**;
- secondary load: **4 Ω**;
- turns ratio: `sqrt(2000/4) = 22.3607`;
- full-primary open-circuit inductance: **2.50 H**;
- each primary half inductance in the coupled-inductor representation: **0.625 H** (with the two halves series-aiding);
- secondary inductance: **5.00 mH**, selected to preserve the 22.36:1 ratio with 2.50 H full primary;
- primary DCR: **22.8 Ω total**, represented as **11.4 Ω per half**;
- secondary DCR: **0.410 Ω total**;
- primary-referred short-circuit leakage: **1.31 mH** at 1 kHz;
- zero-secondary-resistance approximation from `Lleak = Lp(1-k²)` gives `k≈0.999738`.
- because the Hammond 1750W short-circuit test includes the specified 0.410 Ω secondary DCR, the R0.5 three-winding matrix uses primary-half coupling `Kpp=-0.9999` and primary-half-to-secondary coupling `Kps=±0.999798`. This yields an effective full-primary-to-secondary coupling of approximately `0.999823` and is calibrated by the explicit 1 kHz short-circuit deck to reproduce the measured 1.31 mH including the secondary resistance effect. Use the matrix values, not the simplified one-coil approximation.

The mutual coupling sign must retain the factory TR3 dot convention and centre-tapped primary phase. For the two primary halves, the SPICE mutual sign is negative because the inductor references are opposite; primary-to-secondary signs follow the factory dots and the output-polarity trace in R1.34.

The 0.625 H / 5 mH split is an equivalent lumped coupled-inductor representation. It is not a claim about the original winding geometry. Validate the complete three-winding inductance matrix and short-circuit leakage in a transformer-only deck before integrating it.

## 3. Alternate high-inductance replacement corner: Hammond 1760W

The Hammond 1760W is also listed as a 2 kΩ CT, 4/8/16 Ω, 100 W replacement for Fender Twin Reverb / 125A29A. Its published data give:
- full-primary open-circuit inductance: 4.55 H;
- primary leakage inductance: 1.280 mH at 1 kHz, secondary shorted;
- primary DCR: 13.24 Ω (brown-red) + 14.44 Ω (red-blue);
- 4 Ω secondary DCR: 0.110 Ω;
- measured 4 Ω secondary open-circuit inductance: 11.46 mH at 1 kHz.

There is an internal data consistency issue: `sqrt(4.55 H / 11.46 mH) ≈ 19.93:1`, while the nominal 2 kΩ:4 Ω impedance ratio implies 22.36:1 and a ratio-derived secondary inductance of approximately 9.11 mH. Preserve both interpretations:
- R0.7 keeps the published 11.46 mH secondary inductance as measured;
- R0.8 uses 9.11 mH derived from the nominal 2 kΩ:4 Ω impedance ratio.

Neither alternate is to silently override the fixed-4 Ω Hammond 1750W R0.5 baseline. Use the R0.7/R0.8 NFB tests as a bounded high-inductance replacement sensitivity comparison, and record the turns-ratio discrepancy rather than forcing the data to agree.

## 4. Required R0.5 validation

1. Transformer-only open-circuit ratio test: primary plate-to-plate voltage vs 4 Ω secondary, verify 22.36:1.
2. Transformer-only short-circuit test at 1 kHz: verify primary-referred leakage ≈1.31 mH and DCR≈22.8 Ω / 0.410 Ω.
3. Verify winding dots and polarity against the factory schematic.
4. Calibrate mutual coupling with secondary DCR included so the short-circuit test reports 1.31 mH at 1 kHz; the current matrix uses Kpp=−0.9999 and Kps=±0.999798 (effective full-primary coupling ≈0.999823).
4. Re-run the NFB return-ratio deck with the corrected 2 kΩ:4 Ω TR3 and the C12N-derived 4 Ω cabinet load, using the R0.6 Middlebrook two-node voltage-injection ratio `T=-V(NFB_SRC)/V(OUT_HOT)`.
5. Sweep bounded leakage/capacitance around the replacement data; do not infer original Fender winding capacitance from the replacement part.
6. Re-run the complete Normal and Vibrato integrated decks and remeasure output stage current, output voltage, clipping and load power.

## 5. Sources

- Factory C-FD schematic, TR3 identity 125A29A: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763.pdf
- Hammond 1750W replacement specifications and compatibility with Fender 125A29A: https://www.hammfg.com/electronics/transformers/guitar/twin-reverb
- Hammond 1750W detailed replacement parameters: https://btb-elektronik.de/en/1750w-hammond-100w-uebertrager-fender-twinrev.-125a29a-022889/Hamm1750W
- Tube Amp Doctor 125A29A replacement listing, approx. 2 kΩ primary: https://www.tubeampdoctor.com/en/output-transf.-for-fender-twin-rev-showman-rev

## Status

**R0.4 TR3 model: WITHDRAWN for final reference.**  
**R0.5 corrected TR3 surrogate: DEFINED, NOT YET SIMULATED/VALIDATED.**  
Do not mark output-stage transfer, full output power or NFB stability complete until the R0.5 transformer-only and integrated runs pass.
