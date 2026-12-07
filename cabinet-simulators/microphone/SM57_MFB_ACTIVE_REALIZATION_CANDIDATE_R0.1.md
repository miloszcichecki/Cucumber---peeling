# SM57 — active MFB realization candidate R0.1

Date: 2026-12-07
Status: calculated first component candidate; not yet SPICE-validated with the selected op-amp macromodel and not a production BOM.

## 1. Target and realization

The approved on-axis transfer fit is:

`H(s)=0.969386966\,H_{HP}(s)\,H_{PK1}(s)\,H_{PK2}(s)\,H_{LP}(s)`

Each peaking section has the exact dry-plus-band-pass decomposition:

`H_{PK}(s)=1+K\,H_{BP,norm}(s)`

Targets:
- Peak 1: `f0=5.360 kHz`, `Q=1.3335`, `K=1.3355`.
- Peak 2: `f0=10.513 kHz`, `Q=3.7553`, `K=0.6032`.

Candidate topology for each peak:
1. One inverting multiple-feedback (MFB) band-pass stage.
2. One unity inverter to restore the positive band-pass phase.
3. One non-inverting weighted summer combining the dry signal and the restored band-pass signal.

The explicit phase-restoration stage matters: the target transfer is a positive dry-plus-band-pass sum. A lone inverting MFB stage cannot simply be connected to a positive dry summing node and called an equivalent realization.

This is a three-amplifier-section implementation per peak. One input buffer gives seven amplifier sections per microphone channel. MIC1 and MIC2 remain independent paths on the same future card; do not share signal-stage feedback or level-setting components between them.

## 2. MFB design convention and equations

Use the TI *Op Amps for Everyone* MFB band-pass convention with equal capacitors C1=C2=C:

- `R2 = Q / (pi f0 C)`
- `R1 = R2 / (2 K)`
- `R3 = K R1 / (2 Q^2 - K)`
- Recalculated center frequency: `f0 = 1/(2 pi C) * sqrt((R1+R3)/(R1 R2 R3))`
- Recalculated Q: `Q = pi f0 R2 C`
- Recalculated center-gain magnitude: `K = R2/(2 R1)`

The MFB output is inverted at its center frequency. The following inverter restores the phase before the dry-plus-band-pass summer.

Reference: Texas Instruments, *Op Amps for Everyone Design Guide*, Rev. B, §16.5.1.2, MFB Band-Pass. The equations above are tied to that topology and must not be transplanted to a different MFB pin arrangement.

## 3. First E96 component candidates

Both sections use nominal 1.000 nF equal capacitors. Resistors are 1% E96 THT candidates.

| Section | R1 | R2 | R3 | Recalculated f0 | Recalculated Q | Recalculated |K| |
|---|---:|---:|---:|---:|---:|---:|
| Peak 1 | 29.4 kΩ | 78.7 kΩ | 17.8 kΩ | 5.388 kHz | 1.3321 | 1.3384 |
| Peak 2 | 93.1 kΩ | 113 kΩ | 2.05 kΩ | 10.571 kHz | 3.7529 | 0.6069 |

Nominal component-only errors relative to the target:
- Peak 1: center frequency +0.52%, Q −0.10%, center-gain magnitude +0.22%.
- Peak 2: center frequency +0.56%, Q −0.06%, center-gain magnitude +0.61%.

These are first-pass ideal-op-amp calculations. Capacitor tolerance, actual op-amp open-loop response, noise gain, output loading and parasitics are not included.

## 4. Candidate dry-plus-band-pass summer

The MFB stage itself is designed for center-gain magnitude K. After the unity inverter restores its phase, the signal presented to the summer is already `+K·H_BP,norm(s)`. The summer must therefore add the two signals with unity coefficients; it must not apply K a second time.

Use a non-inverting two-input summer:
- R_DRY = 10.0 kΩ from the dry signal to the non-inverting node.
- R_BPF = 10.0 kΩ from the phase-restored MFB output to the same node.
- Rg = 10.0 kΩ from the inverting node to AGND.
- Rf = 10.0 kΩ from output to the inverting node.

With equal source resistors, the non-inverting input receives `(V_DRY + V_BPF)/2`; gain 2 restores the exact sum. Thus the ideal summer gives `V_OUT = V_DRY + V_BPF`, preserving the intended `1 + K·H_BP,norm(s)` section.

This equal-ratio summer is common to both peaks. Its source loading and finite op-amp behaviour still need to be checked in the complete SPICE circuit. These values are not a released BOM.

## 5. First-order ends

Initial THT RC candidates:
- Input HP: 100 nF + 12.4 kΩ, nominal fc ≈128.3 Hz (target 129.37 Hz).
- Final LP: 1.0 nF + 15.8 kΩ, nominal fc ≈10.07 kHz (target 10.00 kHz).

These are first-order estimates only. Source/load impedances and buffering must be represented in the physical deck. The overall 0.969386966 normalization is intentionally left as a calibrated final-stage gain/trim; do not add an arbitrary passive divider before the output load is frozen.

## 6. Amplifier candidate and channel budget

OPA1656 is a possible candidate, not yet selected:
- dual-channel device;
- 53 MHz typical GBW;
- ±2.25 V to ±18 V supply range;
- 3.9 mA typical quiescent current per channel;
- TI publishes a Rev. C PSpice model.

At seven amplifier sections per microphone channel, plan four dual OPA1656 packages per channel (one spare section per channel). Full dual-channel population therefore reserves eight dual packages. This is a package-count estimate only; the actual TI model must be imported and run before selecting the part.

Do not substitute a generic ideal op-amp or an invented macro-model for the final AC, transient, noise, headroom and stability validation.

## 7. Required next validation

1. Obtain and archive the official TI OPA1656 Rev. C PSpice model, then verify compatibility with the chosen ngspice version.
2. Build the literal MFB + inverter + weighted-summer SPICE stages using the values above.
3. Run each stage alone: DC operating point, AC center frequency/Q/gain/phase, and transient at the largest intended signal.
4. Cascade HP → Peak 1 → Peak 2 → LP and compare complex response against the 22 in-band digitized Shure points.
5. Sweep 1% resistor corners and the actual capacitor tolerance/matching; inspect frequency, Q, peak height, normalization and worst-case response.
6. Verify ±12 V headroom, noise, stability, output load and MIC1/MIC2 independence with the real macro-model.

## 8. Explicit release boundary

- Mathematical transfer fit: PASS (approximate graph digitization; RMS residual 0.4615 dB over 40 Hz–15 kHz).
- E96 MFB component synthesis: calculated candidate only.
- Physical active filter: OPEN.
- Official OPA1656 macromodel simulation: OPEN.
- Tolerance/corner validation: OPEN.
- MIC2 duplication and crosstalk validation: OPEN.
- No production BOM, PCB footprint allocation or fabrication release is authorized by this note.
