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
2. One matched unity-difference amplifier that subtracts the inverting MFB output from the dry signal.

The difference stage gives `V_OUT = V_DRY - V_MFB`. Since the MFB output is negative at its band-pass contribution, this realizes the required positive `V_DRY + K·H_BP,norm(s)` response without a separate phase-restoration inverter.

The one-channel chain uses seven amplifier sections: microphone input buffer, post-HP buffer, Peak 1 MFB, Peak 1 difference summer, Peak 2 MFB, Peak 2 difference summer and output buffer. MIC1 and MIC2 remain independent paths on the same future card; do not share signal-stage feedback or level-setting components between them.

## 2. MFB design convention and equations

Use the TI *Op Amps for Everyone* MFB band-pass convention with equal capacitors C1=C2=C:

- `R2 = Q / (pi f0 C)`
- `R1 = R2 / (2 K)`
- `R3 = K R1 / (2 Q^2 - K)`
- Recalculated center frequency: `f0 = 1/(2 pi C) * sqrt((R1+R3)/(R1 R2 R3))`
- Recalculated Q: `Q = pi f0 R2 C`
- Recalculated center-gain magnitude: `K = R2/(2 R1)`

The MFB output is inverted at its center frequency. The following unity-difference stage subtracts that inverted output from the dry signal, restoring the required positive band-pass contribution.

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

The complete E96 cascade was also evaluated with ideal op-amps, including the 310 Ω / 100 kΩ source-load pair, the buffered 12.4 kΩ / 100 nF HP, the loaded LP network and the normalization divider. Relative to 1 kHz, the 22-point 40 Hz–15 kHz RMS residual is 0.4560 dB; maximum absolute residual is 0.9781 dB at 9 kHz. This is a reproducible mathematical candidate result, not a physical OPA1656 simulation or microphone-accuracy claim.

## 4. Candidate dry-plus-band-pass summer

The MFB stage itself is designed for center-gain magnitude K. After the unity inverter restores its phase, the signal presented to the summer is already `+K·H_BP,norm(s)`. The summer must therefore add the two signals with unity coefficients; it must not apply K a second time.

Use a non-inverting two-input summer:
- R_DRY = 10.0 kΩ from the dry signal to the non-inverting node.
- R_BPF = 10.0 kΩ from the phase-restored MFB output to the same node.
- Rg = 10.0 kΩ from the inverting node to AGND.
- Rf = 10.0 kΩ from output to the inverting node.

With equal source resistors, the non-inverting input receives `(V_DRY + V_BPF)/2`; gain 2 restores the exact sum. Thus the ideal summer gives `V_OUT = V_DRY + V_BPF`, preserving the intended `1 + K·H_BP,norm(s)` section.

This equal-ratio summer is common to both peaks. Its source loading and finite op-amp behaviour still need to be checked in the complete SPICE circuit. These values are not a released BOM.

## 5. First-order ends and source/load treatment

The physical candidate deck now includes the source and receiving load:
- Microphone source: 310 Ω Thevenin resistance and 100 kΩ receiving load.
- U1A is an input follower, so the 100 kΩ load is presented to the microphone independently of the filter networks.
- Input HP: 100 nF series capacitor and 16.65 kΩ shunt resistor. The shunt resistor works in parallel with the Peak 1 low-frequency input resistance (R1+R3 = 47.2 kΩ), giving approximately 12.31 kΩ effective resistance and fc ≈129.3 Hz.
- Final LP: 16.2 kΩ series resistor and 1.0 nF shunt capacitor. The following 31.6 kΩ / 1 MΩ normalization divider loads this node; the resulting effective time-constant resistance is about 15.95 kΩ and fc ≈9.98 kHz.
- The normalization divider ratio is 1 MΩ / (1 MΩ + 31.6 kΩ) = 0.96937, then U4B buffers the 100 kΩ output load.

These are calculated first-pass values. The physical deck must confirm the complete response, including interactions with the real MFB input impedances and finite op-amp behavior.

## 6. Amplifier candidate and channel budget

OPA1656 remains a candidate, not a released selection:
- dual-channel device;
- 53 MHz typical GBW;
- ±2.25 V to ±18 V supply range;
- 3.9 mA typical quiescent current per channel.
- TI product page lists a Rev. C PSpice model. A TI Rev. A macro-model from the ngspice upstream examples is now archived under `models/OPA1656_TI_MODEL_REV_A_2019.lib`, with a dual-package pin-order wrapper in `models/OPA1656_DUAL_NGSPICE_WRAPPER_R0.1.lib`.

The one-channel physical candidate uses seven amplifier sections: input buffer, post-HP buffer, two MFB stages, two matched difference summers and output buffer. This is four dual packages per channel, with one spare amplifier section. Full MIC1 + MIC2 population reserves eight dual packages. The current candidate deck uses the archived Rev. A model; the latest TI Rev. C PSpice model still needs a compatibility/import audit before final device selection.

Do not substitute a generic ideal op-amp or an invented macro-model for final AC, transient, noise, headroom and stability validation.

## 7. Required next validation

1. Run the new physical candidate deck with the archived TI Rev. A OPA1656 model; resolve any parser, operating-point or convergence problems.
2. Check each MFB stage, inverter, summer, input buffer and output buffer independently: DC operating point, AC center frequency/Q/gain/phase and transient response.
3. Compare the complete HP → Peak 1 → Peak 2 → LP cascade against the 22 in-band digitized Shure points; retune only from measured/simulated errors.
4. Obtain and audit the latest TI Rev. C PSpice model and compare it against the archived Rev. A model before finalizing OPA1656.
5. Sweep 1% resistor corners and the actual capacitor tolerance/matching; inspect frequency, Q, peak height, normalization and worst-case response.
6. Verify ±12 V headroom, noise, stability, output load and MIC1/MIC2 independence with the real macro-model.

## 8. Explicit release boundary

- Mathematical transfer fit: PASS (approximate graph digitization; RMS residual 0.4615 dB over 40 Hz–15 kHz).
- E96 MFB component synthesis: calculated candidate only.
- Physical active filter: OPEN.
- TI Rev. A OPA1656 model archived; physical cascade simulation: RUNNING / not yet PASS.
- Latest TI Rev. C PSpice model compatibility: OPEN.
- Tolerance/corner validation: OPEN.
- MIC2 duplication and crosstalk validation: OPEN.
- No production BOM, PCB footprint allocation or fabrication release is authorized by this note.
