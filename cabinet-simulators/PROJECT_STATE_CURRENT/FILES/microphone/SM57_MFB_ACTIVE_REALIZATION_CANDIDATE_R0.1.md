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

The one-channel chain uses eight amplifier sections: input HP buffer, Peak 1 MFB, Peak 1 output buffer, Peak 1 difference summer, Peak 2 MFB, Peak 2 output buffer, Peak 2 difference summer and output buffer. MIC1 and MIC2 remain independent paths on the same future card; do not share signal-stage feedback or level-setting components between them.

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

Both sections use nominal 1.000 nF equal capacitors. The listed values are E96 nominal values; use 0.1% THT metal-film resistors for the three critical MFB resistors in each section and pair-match the two 1% THT capacitors to the same nominal value.

| Section | R1 | R2 | R3 | Recalculated f0 | Recalculated Q | Recalculated |K| |
|---|---:|---:|---:|---:|---:|---:|
| Peak 1 | 29.4 kΩ | 78.7 kΩ | 17.8 kΩ | 5.388 kHz | 1.3321 | 1.3384 |
| Peak 2 | 93.1 kΩ | 113 kΩ | 2.05 kΩ | 10.571 kHz | 3.7529 | 0.6069 |

Nominal component-only errors relative to the target:
- Peak 1: center frequency +0.52%, Q −0.10%, center-gain magnitude +0.22%.
- Peak 2: center frequency +0.56%, Q −0.06%, center-gain magnitude +0.61%.

These are first-pass ideal-op-amp calculations. Capacitor tolerance, actual op-amp open-loop response, noise gain, output loading and parasitics are not included.

The complete E96 cascade was also evaluated with ideal op-amps, including the 310 Ω / 102 kΩ source-load pair, the 12 nF / 102 kΩ input HP buffer, the loaded LP network and the normalization divider. Relative to 1 kHz, the 22-point 40 Hz–15 kHz RMS residual is 0.4549 dB; maximum absolute residual is 0.9767 dB at 9 kHz. This is a reproducible mathematical candidate result, not a physical OPA1656 simulation or microphone-accuracy claim.

A separate 32-corner MFB parameter sweep was added for each peak, using 0.1% resistor tolerances and a matched 1% C1=C2 capacitor pair. It checks center frequency, Q and center-gain magnitude independently; it does not yet replace the full-cascade worst-case response sweep.

## 4. Candidate dry-plus-band-pass difference summer

Use a matched unity-difference amplifier for each peak:
- R_DRY = 10.0 kΩ from the dry signal to the non-inverting input.
- R_GND = 10.0 kΩ from the non-inverting input to AGND.
- R_MFB = 10.0 kΩ from the inverting MFB output to the inverting input.
- R_FB = 10.0 kΩ from output to the inverting input.

With matched ratios, `V_OUT = V_DRY - V_MFB`. Because the MFB band-pass output is inverted, this yields the required `V_DRY + K·H_BP,norm(s)` section. Use a matched 0.1% THT resistor set for the four difference-amplifier resistors. This preserves the unity difference ratio and limits common-mode conversion.

The input follower combines the microphone's approximately 100 kΩ receiving load with the first-order HP: 102 kΩ to ground and 12 nF series coupling, including the 310 Ω source resistance. A unity buffer follows each MFB stage so the difference-summer's 10 kΩ input resistor does not load the MFB feedback node. The actual TI model deck must verify finite source impedance, resistor-ratio mismatch and common-mode behavior. These values are not a released BOM.

## 5. First-order ends and source/load treatment

The physical candidate deck now includes the source and receiving load:
- Microphone source: 310 Ω Thevenin resistance and approximately 102 kΩ receiving load.
- U1A is an input high-pass follower: 12 nF series capacitor into 102 kΩ to AGND. With the 310 Ω source resistance, nominal fc ≈129.6 Hz and the microphone sees approximately 102 kΩ.
- U1B is the Peak 1 MFB stage. U2A buffers its output before the 10 kΩ differential-summer input network; U3B does the same for Peak 2.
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

The one-channel physical candidate uses eight amplifier sections: input HP buffer, two MFB stages, two MFB output buffers, two matched difference summers and output buffer. This is four dual packages per channel with no spare amplifier section. Full MIC1 + MIC2 population reserves eight dual packages. The current candidate deck uses the archived Rev. A model; the latest TI Rev. C PSpice model still needs a compatibility/import audit before final device selection.

Do not substitute a generic ideal op-amp or an invented macro-model for final AC, transient, noise, headroom and stability validation.

## 7. Required next validation

1. Run the new physical candidate deck with the archived TI Rev. A OPA1656 model; resolve any parser, operating-point or convergence problems.
2. Check the input HP buffer, each MFB stage, each MFB output buffer, each difference summer and output buffer independently: DC operating point, AC center frequency/Q/gain/phase and transient response.
3. Compare the complete input HP buffer → Peak 1 → Peak 2 → LP cascade against the 22 in-band digitized Shure points; retune only from measured/simulated errors.
4. Obtain and audit the latest TI Rev. C PSpice model and compare it against the archived Rev. A model before finalizing OPA1656.
5. Sweep 1% resistor corners and the actual capacitor tolerance/matching; inspect frequency, Q, peak height, normalization and worst-case response.
6. Verify ±12 V headroom, noise, stability, output load and MIC1/MIC2 independence with the real macro-model.

## 8. Explicit release boundary

- Original analytic graph fit: PASS (approximate digitization; RMS residual 0.4615 dB over 40 Hz–15 kHz).
- Ideal-op-amp E96 component cascade: PASS in the mathematical regression (RMS residual 0.4549 dB; maximum absolute residual 0.9767 dB).
- E96 MFB component synthesis: calculated candidate only.
- Physical active filter: OPEN.
- TI Rev. A OPA1656 model archived; physical cascade simulation: RUNNING / not yet PASS.
- Latest TI Rev. C PSpice model compatibility: OPEN.
- Tolerance/corner validation: OPEN.
- MIC2 duplication and crosstalk validation: OPEN.
- No production BOM, PCB footprint allocation or fabrication release is authorized by this note.
