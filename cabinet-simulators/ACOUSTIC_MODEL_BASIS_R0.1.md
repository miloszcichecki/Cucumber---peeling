# CAB FENDER — acoustic target model basis R0.1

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

A free open-cabinet model provides a generic 2×12 open-back reference with:
- rear-wave path difference: 0.50 m;
- rear-wave low-frequency level: 0.95;
- two-driver geometry treated separately from the individual driver's electrical impedance.

These are generic model values, not verified dimensions of a particular Fender Twin cabinet. They are retained as a starting point only. The cabinet's actual rear-panel opening and baffle geometry must be represented before freezing the low-frequency target.

The speaker's free-air resonance and the rear-wave cancellation are separate mechanisms; do not collapse them into one arbitrary high-pass corner without checking the combined response.

## 4. Bassman 4×10 closed/ported cabinet — provisional alignment screen

The previous 75.4 L figure is a preliminary cabinet-volume estimate only. It is **not** a confirmed net internal volume. For this screening calculation only, assume:
- total net volume Vb = 75.4 L;
- four identical P10R drivers share the air volume equally;
- volume per driver = 18.85 L;
- Vas per driver = 27.4 L;
- alpha = Vas / Vb_per_driver = 1.45358.

### Why a sealed box is not the selected baseline

For a sealed box, the first-order small-signal estimate is:
- stiffening factor = sqrt(1 + alpha) = 1.56639;
- system resonance Fc = Fs × stiffening = 151.94 Hz;
- system Qtc = Qts × stiffening = 2.5376.

This is a very high-Q sealed alignment and produces a pronounced upper-bass resonance. It is not a suitable neutral sealed-box approximation for this simulator.

### Ported candidate

A provisional bass-reflex tuning target of Fb = 80 Hz is used for the next modelling stage. With the ideal fourth-order vented-box denominator and the above provisional Vb:
- h = Fb / Fs = 0.82474;
- normalized denominator coefficients: s⁴ + 0.617284 s³ + 3.133781 s² + 0.419876 s + 0.680200;
- this model is a small-signal alignment screen, not a validated guitar-cabinet measurement.

A geometric Helmholtz screen for Vb = 75.4 L and Fb = 80 Hz gives the following **candidate only**:
- slot area S = 300 cm² (for example 400 mm × 75 mm);
- effective acoustic length Leff ≈ 185 mm;
- approximate two-end circular-equivalent correction ≈ 143 mm;
- implied physical length ≈ 43 mm.

The slot-end correction is only a circular-equivalent approximation; a wide rectangular slot does not have the same end correction as a round port. Do not release this port geometry for construction until the net volume, actual slot aspect ratio, end correction and port air velocity have been checked.

The P10R Qts of 1.62 is unusually high for a conventional bass-reflex alignment. The ported response must therefore be evaluated as a guitar-cabinet voicing target, not as a textbook flat hi-fi alignment. A final HPF must also prevent the sub-guitar-frequency excursion peak from entering the signal path.

## 5. Provisional target-response checkpoints

The following values are relative to 1 kHz and come from the source-backed parametric speaker fits combined with the provisional enclosure screens above. They are suitable for comparing the first analogue filter synthesis; they are not final measured-response claims.

| Frequency | Twin 2×12 open-back | Bassman 4×10 ported |
|---:|---:|---:|
| 70 Hz | −13.53 dB | −2.03 dB |
| 80 Hz | −10.05 dB | +0.70 dB |
| 100 Hz | −4.87 dB | +3.68 dB |
| 113 Hz | −2.67 dB | +3.69 dB |
| 150 Hz | +0.38 dB | +1.95 dB |
| 250 Hz | +2.15 dB | −0.14 dB |
| 500 Hz | −0.86 dB | −0.87 dB |
| 1 kHz | 0.00 dB | 0.00 dB |
| 1.5 kHz | −0.78 dB | +2.02 dB |
| 2 kHz | +0.08 dB | +1.28 dB |
| 3 kHz | −1.30 dB | +2.42 dB |
| 4 kHz | +1.50 dB | −2.55 dB |
| 6 kHz | −1.15 dB | −2.83 dB |
| 8 kHz | −5.52 dB | −7.17 dB |
| 10 kHz | −8.75 dB | −10.59 dB |

The model shows why the two circuits cannot share a common EQ network: the Twin has stronger low-frequency cancellation from the open back, while the P10R ported candidate retains more output around 80–150 Hz and has a different upper-mid breakup pattern.

## 6. Engineering state

- Driver electrical array models: **SPICE PASS** (see DRIVER_ARRAY_IMPEDANCE_VALIDATION_R0.2.md).
- Manufacturer T/S parameter transcription: **PASS, current datasheet basis**.
- Speaker response chart fits: **PROVISIONAL**, hand-fitted source model with approximately ±2 dB uncertainty.
- Twin open-back geometry: **PROVISIONAL**, generic path-length model; exact Fender rear opening not yet frozen.
- Bassman net volume and port geometry: **OPEN**, 75.4 L is preliminary only; 80 Hz/300 cm² slot is a candidate screen.
- Microphone response and mic position: **EXCLUDED**.
- Analog filter component values: **OPEN / NOT RELEASED**.
- Full two-channel SPICE response, tolerance corners and output-level match: **NOT RUN**.
- PCB schematic, placement, routing and BOM: **NOT RELEASED**.

## 7. Next engineering gates

1. Freeze enclosure geometry and net volume from actual panel thickness, baffle, back-panel and driver-displacement allowances.
2. Refine the Bassman port using the confirmed volume and a rectangular-slot end-correction model; screen port velocity and excursion.
3. Fit the two independent analogue transfer functions to the speaker-plus-cabinet targets, with no microphone terms.
4. Implement component-level THT filters and run ngspice AC, transient, level, noise and tolerance-corner tests.
5. Match Twin and Bassman output levels to within 0.5 dB without using tonal EQ as a level correction.
6. Only after both circuits pass, release the 60 × 90 mm single-card schematic, placement, routing and BOM.
