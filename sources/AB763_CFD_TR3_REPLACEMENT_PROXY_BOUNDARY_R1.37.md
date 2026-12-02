# AB763 TR3 replacement-transformer parameter proxy — R1.37

**Date:** 2026-12-03  
**Factory authority:** Fender AB763 C-FD drawing identifies TR3 as 125A29A and the speaker output as nominal 4 Ω. It does not publish winding inductance, leakage inductance, winding capacitance, or DCR.  
**Purpose:** establish a defensible comparison proxy for NFB sensitivity testing; this is not a claim that the original 125A29A has Hammond 1760W measurements.

## 1. Published replacement data used

Hammond's official Twin Reverb replacement listing identifies 1760W as an output-transformer replacement for AB763 Twin Reverb and associates it with Fender 125A29A. The published 1760W 4 Ω data listing gives:
- primary inductance: 4.55 H (Brown–Blue, 1 kHz, 1 V open circuit);
- primary leakage inductance: 1.28 mH (Brown–Blue, 1 kHz, 1 V with secondary shorted);
- primary DCR: 14.44 Ω + 13.24 Ω for the two centre-tapped halves;
- 4 Ω secondary inductance: 11.46 mH;
- 4 Ω secondary DCR: 0.110 Ω.

Sources:
- Hammond official 1760W specification sheet: https://www.hammfg.com/files/parts/pdf/1760W.pdf
- Hammond official 1760W product page: https://www.hammfg.com/part/1760W
- Hammond official Twin Reverb replacement listing: https://www.hammfg.com/electronics/transformers/guitar/twin-reverb

The replacement's measured parameters are useful bounds for a plausible paper-wound Fender-compatible OT. They are not original Fender factory test data for the C-FD 125A29A.

## 2. R0.7 proxy translation

The NFB test deck uses two equal primary-half inductors, each 1.1375 H, so their series-aiding full-primary inductance is 4.55 H. The half-winding DCRs are kept distinct at 14.44 Ω and 13.24 Ω. The 4 Ω secondary is 11.46 mH with 0.110 Ω DCR.

The short-circuit leakage ratio is translated into a first-order coupling estimate:

\[
k=\sqrt{1-\frac{1.28\,\mathrm{mH}}{4.55\,\mathrm{H}}}=0.999859
\]

The model applies this coupling magnitude to each primary-half/secondary pair and the corresponding opposing sign to the centre-tapped primary mutual coupling. The calculation is a simplified coupled-inductor equivalent; it does not reconstruct winding geometry, distributed capacitance, interleaving, core loss, or frequency-dependent permeability.

Canonical tests:
- `tests/AB763_NFB_RETURN_RATIO_HAMMOND_1760W_PROXY_R0.7.cir` — published 11.46 mH secondary L
- `tests/AB763_NFB_RETURN_RATIO_HAMMOND_1760W_PROXY_R0.8.cir` — nominal-ratio-consistent derived secondary L

## 3. Published-data consistency issue and second proxy

The Hammond specification sheet labels the primary as 2,000 Ω CT and the 4 Ω secondary, which implies a nominal turns ratio of \(\sqrt{2000/4}=22.36:1\). Yet its separately tabulated open-circuit inductances, 4.55 H primary and 11.46 mH secondary, imply only \(\sqrt{4.55/0.01146}=19.93:1\). The published inductance and nominal impedance ratio are therefore not mutually consistent if interpreted as one ideal coupled-inductor pair.

Two explicit test decks preserve rather than conceal this discrepancy:
- R0.7 uses the published 11.46 mH secondary inductance literally. It is a raw published-inductance sensitivity point, not ratio-consistent.
- R0.8 retains the 2,000:4 nominal impedance ratio and measured 4.55 H primary inductance, deriving \(L_s=4.55/22.36^2=9.11\,\mathrm{mH}\). It keeps the published primary leakage and DCR values.

The R0.8 model is the more appropriate first-order transformer ratio model for the Twin's nominal 2 kΩ:4 Ω interface; R0.7 remains as a documented alternate sensitivity test.

## 4. Interpretation boundary

- Factory TR3 identity, primary/secondary connection and NFB polarity remain governed by the Fender C-FD schematic/layout.
- Hammond 1760W is a compatible replacement proxy only.
- R0.4's ideal-coupled model and K=0.995/K=0.990 tests are sensitivity points, not credible assertions about the factory OT's measured coupling coefficient.
- A PASS requires the return-ratio response to meet stability margins over a justified OT/load envelope, not merely one replacement proxy.
- No undocumented winding capacitance is inserted. Any capacitance sweep must be explicitly labelled an engineering sensitivity range until a primary measurement or manufacturer specification is available.


## 5. R0.7 ngspice result

The R0.7 raw published-inductance proxy completed in workflow run 76 (ngspice 45.2; run id `46997837234`; artifact id `15668522571`). Using the C12N-derived two-driver load and factory-dot polarity, the return-ratio data gives:
- unity crossing ≈130.896 kHz, phase ≈−185.45°, phase margin ≈−5.45°;
- second unity crossing ≈654.700 kHz, phase ≈−254.30°, phase margin ≈−74.30°;
- phase −180° crossing ≈46.56 kHz, gain margin ≈−0.293 dB.

Thus the raw 11.46 mH secondary-inductance interpretation does **not** pass the small-signal NFB margin test. R0.8 is the ratio-consistent follow-up and must be evaluated separately. These negative margins are properties of the current reduced-order loop model, not proof that the real 125A29A-equipped amplifier oscillates; model fidelity and the exact load remain open.


## 6. R0.8 ratio-consistent ngspice result

The R0.8 ratio-consistent deck completed in workflow run 77 (ngspice 45.2; run id `46998235586`; artifact id `15669345041`). It retains the nominal 2,000:4 ratio and 4.55 H primary inductance, deriving 9.11 mH secondary inductance. With the same C12N-derived load and factory-dot polarity:
- unity crossing ≈119.255 kHz, phase ≈−185.57°, phase margin ≈−5.57°;
- second unity crossing ≈611.306 kHz, phase ≈−255.17°, phase margin ≈−75.17°;
- phase −180° crossing ≈41.652 kHz, gain margin ≈−0.276 dB.

R0.8 therefore also does **not** pass the current small-signal NFB margin test. The negative high-frequency margins persist after enforcing the nominal 2k:4 ratio. The R0.5 Hammond 1750W model and the integrated R0.5 output stage remain the next comparison, and no physical instability claim is made from these reduced-order models.
