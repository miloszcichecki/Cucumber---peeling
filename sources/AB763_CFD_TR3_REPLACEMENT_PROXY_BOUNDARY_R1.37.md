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

The 1.28 mH short-circuit leakage is calibrated in the explicit three-winding AC network, including the unequal 14.44/13.24 Ω primary-half DCR and 0.110 Ω secondary DCR. The primary-half mutual coupling is set to `Kpp=-0.9999`. The per-half-to-secondary coupling is:
- R0.7 raw 11.46 mH secondary: `Kps=0.99983549`;
- R0.8 ratio-derived 9.11 mH secondary: `Kps=0.99983617`.

These are per-half mutual coefficients; the effective full-primary-to-secondary coupling is different because the two primary halves combine in series. Do not substitute the simple `sqrt(1-Lleak/Lprimary)` estimate directly as the per-half K value. The model remains a simplified coupled-inductor equivalent and does not reconstruct winding geometry, distributed capacitance, interleaving, core loss, or frequency-dependent permeability.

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


## 5. Status of R0.7/R0.8 return-ratio runs

The earlier R0.7/R0.8 numerical margins recorded below this section in prior revisions are withdrawn. Those first-pass extractions used an incorrect return-ratio expression and the initial assumed transformer polarity. The canonical decks have since been corrected to:
- factory C-FD TR3 dot polarity at the named speaker-hot interface;
- the Middlebrook two-node voltage-injection ratio `T = V_Y/V_X = -V(NFB_SRC)/V(OUT_HOT)`, with `V_Z=V_X+V_Y`;
- explicit distinction between the 1760W raw 11.46 mH secondary-inductance interpretation (R0.7) and the 9.11 mH nominal-2k:4-ratio interpretation (R0.8).

The current R0.7/R0.8 workflow artifacts must be inspected before reporting margins. Also verify the voltage-injection impedance condition (output-side impedance sufficiently lower than the feedback-side impedance) over the claimed frequency range. Do not treat the withdrawn first-pass values as stability results.

## 6. Interpretation boundary

- Factory TR3 identity, primary/secondary connection and NFB polarity remain governed by the Fender C-FD schematic/layout.
- Hammond 1760W is a compatible replacement proxy only.
- R0.4's ideal-coupled model and the first-pass K-corner / R0.7 / R0.8 numbers are sensitivity history, not credible assertions about the factory OT's measured stability.
- A PASS requires the return-ratio response to meet stability margins over a justified OT/load envelope, not merely one replacement proxy.
- No undocumented winding capacitance is inserted. Any capacitance sweep must be explicitly labelled an engineering sensitivity range until a primary measurement or manufacturer specification is available.
