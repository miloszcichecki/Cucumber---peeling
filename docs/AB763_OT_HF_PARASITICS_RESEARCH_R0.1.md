# AB763 R0.7 output-transformer high-frequency parasitic research checkpoint — R0.1

## Why this checkpoint exists

The R0.3 NFB return-ratio sweep still has `|L|=1.2127` (+1.675 dB) at 100 MHz and an additional unity crossing near 82.6 MHz. The present OT proxy has no explicit interwinding, winding-to-core or lead/layout capacitances. Its endpoint-closed Nyquist winding estimate is therefore not reliable, and no NFB stability verdict is accepted.

## Identified reference transformer

The current diagnostic source describes TR3 as a replacement-derived model for the Fender 125A29A, using the Hammond 1750W electrical basis.

Hammond's official 1750 Series catalog lists 1750W as a 100 W push-pull transformer, 2,000 Ω CT primary and 4 Ω secondary, paper wound, and cross-references Fender 125A29A. Official catalog: https://www.hammfg.com/electronics/transformers/classic/1750

The official 1750W specification sheet publishes:

- Primary impedance: 2,000 Ω CT; secondary: 4 Ω.
- Primary inductance: 2.50 H, measured open-circuit at 1 kHz / 1 V.
- Primary leakage inductance: 1.31 mH, measured short-circuit at 1 kHz / 1 V.
- Primary DCR: 22.8 Ω (brown-to-blue); secondary DCR: 0.410 Ω.
- Frequency response: 70 Hz–15 kHz, 0/−1 dB referenced to 1 kHz.
- Minimum 9-inch primary and secondary leads.

Official specification sheet: https://www.hammfg.com/files/parts/pdf/1750W.pdf

The published sheet does **not specify** primary-to-secondary capacitance, winding-to-core/chassis capacitance, inter-section capacitance or a high-frequency impedance/phase response beyond the stated audio response. Those values must not be invented or inferred from the 70 Hz–15 kHz response specification.

## Current SPICE representation

The R0.7 diagnostic OT proxy currently includes:

- Primary half-winding DCR: 11.4 Ω each (22.8 Ω total).
- Primary half-winding inductors: 0.625 H each, coupled.
- Secondary DCR: 0.410 Ω.
- Secondary inductance: 5 mH.
- Coupling coefficients: `K_OT_PRIMARY=-0.9999`, `K_OT_HOT=-0.9999`, `K_OT_COLD=-0.9999`.

It contains no explicit capacitance between primary and secondary, between primary sections, from windings to core/chassis, or from the transformer leads to the chassis/nearby wiring. The existing model is therefore grounded for its low-/mid-frequency L, DCR and leakage data, but its high-frequency return-ratio tail is not validated.

## Required parasitic categories before a new NFB corner sweep

Do not populate numeric min/typ/max values until supported by a credible measurement, a comparable transformer datasheet or a defensible transformer-design reference. The parameter ledger must distinguish:

1. Primary end-to-end / section-to-section capacitance.
2. Primary-to-secondary capacitance.
3. Primary-to-core/chassis capacitance.
4. Secondary-to-core/chassis capacitance.
5. Primary and secondary lead capacitance to chassis and adjacent wiring.
6. Feedback lead capacitance from OUT_HOT to the NFB divider and from NFB node to the cold PI grid.
7. Relevant winding/core loss and frequency-dependent leakage terms, if supported by data.

Keep each capacitance's terminal definition explicit. Do not replace several physically different capacitances with one arbitrary capacitor across the transformer.

## Next action

Find credible measured ranges for comparable 100 W, 2 kΩ CT : 4 Ω, paper-wound push-pull audio output transformers, or obtain an impedance/capacitance measurement of a representative unit. Only then create a diagnostic parasitic subcircuit and run low/typ/high corner sweeps of the NFB return ratio. Keep all parasitic additions in diagnostic derivatives until the evidence and stability results are reviewed; do not edit the canonical R0.7 transformer model yet.
