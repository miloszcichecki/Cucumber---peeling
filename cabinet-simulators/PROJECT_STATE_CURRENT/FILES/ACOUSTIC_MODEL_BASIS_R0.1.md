# CAB FENDER — acoustic target model basis R0.3

**Scope:** two independent cabinet-only analogue simulator paths on one 60 × 90 mm card. No microphone model, microphone position, room, or microphone-axis coloration is included. Only free, legally accessible data are used.

**Important:** this is a source-backed engineering target model, not a measured response of the user's physical cabinets. No physical reference cabinets are available.

## 1. Locked project scope

- CAB-F1: Fender Twin Reverb AB763, 2 × Jensen C12N 12-inch drivers, 8 Ω each in parallel (4 Ω nominal), semi-open/open-back cabinet.
- CAB-F2: Tweed Bassman 5F6-A, 4 × Jensen P10R 10-inch drivers, 8 Ω each in parallel (2 Ω nominal), closed/ported cabinet as previously requested.
- The two signal paths remain independent. Only supply rails and ground may be shared.
- No other amplifier/cabinet families and no microphone simulation.

The Bassman ported enclosure is a project-specific design choice, not a claim that the original factory Bassman cabinet used a bass-reflex port. Its port dimensions and tuning remain provisional until the actual net enclosure volume and panel geometry are frozen.

## 2. Free source data

### Jensen driver parameters

The current Jensen manufacturer specification sheets provide the electrical and Thiele–Small parameters used in the existing R0.1 driver-array models:

- C12N 8 Ω: Re 6.05 Ω, Le 0.90 mH at 1 kHz, Fs 113 Hz, Qms 7.52, Qts 1.02, Mms 29.9 g, Cms 66 µm/N, BL 10.46 Tm, Vas 22.6 L, sensitivity 97.7 dB.
- P10R 8 Ω: Re 6.68 Ω, Le 0.54 mH at 1 kHz, Fs 97 Hz, Qms 14.83, Qts 1.62, Mms 15.2 g, Cms 177 µm/N, BL 5.83 Tm, Vas 27.4 L, sensitivity 94.2 dB.

Sources:
- Jensen C12N specification: https://www.jensentone.com/specification-sheet/16
- Jensen P10R specification: https://www.jensentone.com/specification-sheet/36

### Open-source frequency-response fits

The free GPL-3.0 Cathode project publishes speaker-only parametric fits based on manufacturers' 1 W / 1 m response charts. Its comments identify the response points as hand-fitted to about ±2 dB, not direct measurements or copied IRs. The speaker catalogue separates driver response, cabinet response and microphone response. This project uses only the speaker parameters and the cabinet terms needed for the two designs; all microphone, placement, proximity, room and axis-dependent terms are excluded.

Source:
- https://github.com/Rikarin/Cathode/blob/master/engine/src/Cathode.Dsp/Cabinets/CabCatalogue.cs
- Repository licence: GPL-3.0.

Published-chart fit used as the provisional speaker-response target:

| Feature | Twin C12N per driver | Bassman P10R per driver |
|---|---:|---:|
| Low-frequency resonance | 113 Hz, Qts 1.02 | 97 Hz, Qts 1.62 |
| Breakup/presence feature 1 | +3 dB at 2.0 kHz, Q 1.5 | +3 dB at 1.5 kHz, Q 1.5 |
| Feature 2 | −2 dB at 3.0 kHz, Q 3.0 | +4 dB at 3.0 kHz, Q 2.0 |
| Feature 3 | +4 dB at 4.0 kHz, Q 2.5 | −3 dB at 4.2 kHz, Q 3.0 |
| Feature 4 | +2 dB at 6.0 kHz, Q 3.0 | +2 dB at 5.5 kHz, Q 3.0 |
| Upper response roll-off | 7.0 kHz, 2nd order | 6.0 kHz, 2nd order |

These features are provisional model targets with approximately ±2 dB chart-fit uncertainty. They are not yet a final set of physical analogue filter values.

## 3. Twin Reverb 2×12 semi-open cabinet

A free open-cabinet model provides a generic 2×12 open-back reference with a rear-wave path difference of 0.50 m and a low-frequency rear-wave level near 0.95. These are generic model values, not verified dimensions of a particular Fender Twin cabinet.

Because the project explicitly excludes microphone position, microphone axis, room and spatial comb filtering, the open-back effect is reduced to its low-frequency dipole envelope only. The first-order corner is estimated as fc = c / (2πL) = 343 / (2π × 0.50) = 109.18 Hz. No high-frequency path-delay comb notches are included. The two-driver array geometry remains separate from the individual driver's electrical impedance.

The Twin low-frequency target therefore consists of:
- one first-order dipole high-pass at 109.18 Hz;
- the C12N free-air second-order resonance at 113 Hz, Qts 1.02.

The actual rear-panel opening and baffle geometry must be represented before freezing the target. This approximation deliberately avoids microphone/axis-dependent response.

## 4. Bassman 4×10 closed/ported cabinet — corrected alignment screen

The previous 75.4 L figure is a preliminary cabinet-volume estimate only. It is **not** a confirmed net internal volume. For this screening calculation only, assume:
- total net volume Vb = 75.4 L;
- four identical P10R drivers share the air volume equally;
- volume per driver = 18.85 L;
- Vas per driver = 27.4 L;
- alpha = Vas / Vb_per_driver = 1.45358;
- driver Fs = 97 Hz and Qts = 1.62.

### Sealed-box cross-check

For a sealed box, the first-order small-signal estimate is:
- stiffening factor = sqrt(1 + alpha) = 1.56639;
- system resonance Fc = Fs × stiffening = 151.94 Hz;
- system Qtc = Qts × stiffening = 2.5376.

This is a very high-Q sealed alignment and produces a pronounced upper-bass resonance. It is not a suitable neutral sealed-box approximation for this simulator.

### Ported candidate using the Small fourth-order model

The ported response is calculated with the fourth-order vented-box transfer function from Richard H. Small's small-signal analysis, including enclosure-loss factor QL. This replaces the free-air second-order driver high-pass; do **not** cascade the free-air Fs/Qts high-pass on top of the vented-box transfer function.

Source: R. H. Small, “Vented-Box Loudspeaker Systems—Part 1: Small-Signal Analysis,” JAES 21(5), 1973: https://aes.org/publications/elibrary-page/?id=1967. Equation overview and coefficients: https://speakerbench.com/doc/alignment_theory.html

Provisional candidate:
- port tuning Fb = 80 Hz;
- tuning ratio h = Fb / Fs = 0.82474;
- enclosure loss factor QL = 7 (engineering assumption; not measured);
- normalized frequency variable x = s / (2π Fs sqrt(h));
- denominator: x⁴ + a3 x³ + a2 x² + a1 x + 1;
- a1 = 0.717894, a2 = 3.887893, a3 = 0.809450;
- characteristic normalization frequency Fs sqrt(h) = 88.05 Hz.

The calculated vented-box response has a broad peak of approximately +9.6 dB around 169 Hz relative to its high-frequency asymptote (about +10.0 dB for the lossless QL→∞ case). This is a material result: with P10R Qts=1.62 and the preliminary 75.4 L volume, the ported alignment is strongly non-flat in the upper bass. The ported requirement is retained as the project brief, but this peak must remain visible in the target until a defensible cabinet reference or a revised enclosure alignment justifies changing it. Do not silently flatten it with an arbitrary EQ notch.

A geometric Helmholtz screen for Vb = 75.4 L and Fb = 80 Hz gives the following **candidate only**:
- slot area S = 300 cm² (for example 400 mm × 75 mm);
- effective acoustic length Leff ≈ 185 mm;
- approximate two-end circular-equivalent correction ≈ 143 mm;
- implied physical length ≈ 43 mm.

The slot-end correction is only a circular-equivalent approximation; a wide rectangular slot does not have the same end correction as a round port. Do not release this port geometry for construction until the net volume, actual slot aspect ratio, end correction and port air velocity have been checked.

## 5. Corrected target-response checkpoints (R0.2)

The following values are relative to 1 kHz. Values from 20 Hz to 1 kHz are recalculated directly from the stated Twin dipole × C12N resonance model and the stated Small vented-box polynomial respectively. The previous table contained inconsistent values and is superseded. The upper-band values above 1 kHz remain provisional chart-fit targets. The low-frequency equations are:
- the Small fourth-order ported response (QL=7, Vb=75.4 L, Fb=80 Hz);
- the P10R speaker-chart breakup peaks/dips and 6 kHz upper roll-off;
- no microphone, room, microphone position, or axis response.

They are a model target, not a measured Bassman response.

| Frequency | Twin 2×12 open-back | Bassman 4×10 ported |
|---:|---:|---:|
| 20 Hz | −44.83 dB | −50.00 dB |
| 26 Hz | −38.00 dB | −39.49 dB |
| 40 Hz | −26.79 dB | −18.49 dB |
| 50 Hz | −21.00 dB | −9.44 dB |
| 70 Hz | −12.42 dB | −8.81 dB |
| 80 Hz | −9.21 dB | −7.27 dB |
| 100 Hz | −4.57 dB | −3.36 dB |
| 113 Hz | −2.70 dB | −0.54 dB |
| 150 Hz | −0.50 dB | +7.77 dB |
| 169 Hz | −0.19 dB | +9.64 dB |
| 200 Hz | −0.01 dB | +7.52 dB |
| 250 Hz | +0.05 dB | +4.34 dB |
| 500 Hz | +0.02 dB | +0.76 dB |
| 1 kHz | 0.00 dB | 0.00 dB |
| 1.5 kHz | +1.21 dB | +1.92 dB |
| 2 kHz | +2.47 dB | +1.15 dB |
| 3 kHz | −0.11 dB | +2.27 dB |
| 4 kHz | +3.32 dB | −2.71 dB |
| 6 kHz | +0.45 dB | −3.00 dB |
| 8 kHz | −4.03 dB | −7.34 dB |
| 10 kHz | −7.30 dB | −10.75 dB |

For Bassman, the transfer used is H(x)=x⁴/(x⁴+a3·x³+a2·x²+a1·x+1), with x=j·f/88.0909 Hz and coefficients stated in Section 4. For Twin, H is the product of the first-order 109.18 Hz high-pass and the 113 Hz/Q=1.02 second-order high-pass. Both are normalized by their own magnitude at 1 kHz. The Bassman peak is +9.64 dB at 169 Hz (not +8.36 dB as in the superseded table). The Twin's open-back low-frequency dipole envelope is a much steeper low-end roll-off without importing microphone/axis comb filtering. These results confirm that the two circuits need independent filter networks.

## 6. Engineering state

- Driver electrical array models: **SPICE PASS** (see DRIVER_ARRAY_IMPEDANCE_VALIDATION_R0.2.md).
- Manufacturer T/S parameter transcription: **PASS, current datasheet basis**.
- Speaker response chart fits: **PROVISIONAL**, hand-fitted source model with approximately ±2 dB uncertainty.
- Twin open-back geometry: **PROVISIONAL**, generic path-length model; exact Fender rear opening not yet frozen.
- Bassman net volume and port geometry: **OPEN**, 75.4 L is preliminary only; 80 Hz/300 cm² slot is a candidate screen.
- Bassman ported response: **MODELLED**, strong approximately +9.6 dB upper-bass peak around 169 Hz; acoustic reference not independently measured.
- Microphone response and mic position: **EXCLUDED**.
- Twin and Bassman low-frequency filter blocks: **SPICE PASS**, ideal-opamp transfer validation in LOW_FREQUENCY_FILTER_DESIGN_R0.1.md.
- Remaining low-mid/presence/high-cut filters and full two-channel SPICE response: **OPEN / NOT RUN**.
- Actual op-amp macro-model, noise, finite-GBW, stability and full tolerance corners: **NOT RUN**.
- PCB schematic, placement, routing and BOM: **NOT RELEASED**.

## 7. Next engineering gates

1. Freeze enclosure geometry and net volume from actual panel thickness, baffle, back-panel and driver-displacement allowances.
2. Refine the Bassman port using the confirmed volume and a rectangular-slot end-correction model; screen port velocity and excursion.
3. Fit the two independent analogue transfer functions to the speaker-plus-cabinet targets, with no microphone terms. Twin low-frequency starting point: HP1 109.18 Hz plus HP2 113 Hz/Q1.02. Bassman low-frequency starting point: Small fourth-order vented model; do not double-count the free-air P10R resonance.
4. Implement component-level THT filters and run ngspice AC, transient, level, noise and tolerance-corner tests.
5. Match Twin and Bassman output levels to within 0.5 dB without using tonal EQ as a level correction.
6. Only after both circuits pass, release the 60 × 90 mm single-card schematic, placement, routing and BOM.
