# Passive 1 kHz gain sensitivity R1.1 — Twin and Bassman

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Workflow run: 47712809103 — SUCCESS
Run URL: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47712809103
Workflow commit: 575d8fb66d5a249cb4c6b343e373a9ae9e2d9de4
Runner: cabinet-simulators/run_passive_gain_sensitivity_r11.py

## Method
- One-at-a-time perturbation of all 92 passive components in the complete two-cabinet PEQ network.
- 184 ngspice perturbation runs plus one nominal run.
- This ranking runner applies a standardized perturbation to every passive: resistors ±1%, all capacitors ±5%. It does NOT apply the targeted ±1% capacitor list used by the 512-sample R1.0 Monte Carlo candidate. Therefore the capacitor deviations below are a sensitivity screen at ±5%, not the actual expected deviation of the current candidate for capacitors already selected at ±1%.
- Report ranks the absolute change at 1 kHz separately from the maximum change across the 14 measured frequency points.
- Generic finite-GBW op-amp model only (100 dB DC gain, 10 MHz GBW, 25 Ω output resistance, ±12 V rails). Not a TLE2074 manufacturer model.

## Results — largest absolute 1 kHz gain deviations for one tolerance excursion

### Twin Reverb 2x12
| Component | Assumed tolerance | |delta at 1 kHz| |
|---|---:|---:|
| R_TW_SUM_FB | ±1% | 0.0873 dB |
| R_TW_DRY | ±1% | 0.0787 dB |
| R_TW_INV_IN | ±1% | 0.0778 dB |
| R_TW_INV_FB | ±1% | 0.0777 dB |
| C_T1_INV | ±5% | 0.0629 dB |
| R_TW_GND | ±1% | 0.0453 dB |
| R_TW_FB | ±1% | 0.0451 dB |
| R_TW_ATTEN_SER | ±1% | 0.0435 dB |
| R_TW_ATTEN_SHUNT | ±1% | 0.0398 dB |
| R_TW_LP_G | ±1% | 0.0319 dB |
| R_TW_LP_F | ±1% | 0.0317 dB |
| C_T1_OUT | ±5% | 0.0242 dB |

### Tweed Bassman 4x10
| Component | Assumed tolerance | |delta at 1 kHz| |
|---|---:|---:|
| C_B2_3 | ±5% | 0.4573 dB |
| C_B1_3 | ±5% | 0.4465 dB |
| C_B1_1 | ±5% | 0.4455 dB |
| C_B2_1 | ±5% | 0.4450 dB |
| C_B1_INV | ±5% | 0.1149 dB |
| R_B_SUM_FB | ±1% | 0.0873 dB |
| R_B_DRY | ±1% | 0.0720 dB |
| R_B_INV_IN | ±1% | 0.0712 dB |
| R_B_INV_FB | ±1% | 0.0710 dB |
| C_B1_OUT | ±5% | 0.0503 dB |
| R_B_LP_G | ±1% | 0.0314 dB |
| R_B_LP_F | ±1% | 0.0312 dB |

## Interpretation
- Twin's 1 kHz gain sensitivity under the standardized perturbations is led by the summer feedback resistor, dry-path weight, and unity-inverter input/feedback resistors. This points to ratio/matching control in the summing and inverter networks rather than blanket capacitor tightening.
- Bassman's four largest contributors under the standardized ±5% screen are LF-network capacitors C_B2_3, C_B1_3, C_B1_1 and C_B2_1. All four are already in the selected ±1% capacitor set used by the 512-sample R1.0 candidate. Their ~0.45 dB values therefore overstate the current candidate's expected single-part excursion; a dedicated OAT run using the actual ±1%/±5% grade map is still required to quantify it.
- Sensitivity values are one-at-a-time excursions at the assumed tolerance limits. They are not additive worst-case bounds and do not include component correlations or simultaneous interactions.
- Because resistor and capacitor perturbations use different tolerance magnitudes, compare the reported deviations as actual current tolerance impact, not as intrinsic normalized sensitivity per percent.

## Required next test
Run deterministic simultaneous corner cases on the identified gain-setting groups:
1. Twin summer/inverter ratio network: R_TW_SUM_FB, R_TW_DRY, R_TW_INV_IN, R_TW_INV_FB, then include R_TW_GND and R_TW_FB interaction.
2. Re-run the Bassman LF network with the actual R1.0 candidate grade map: C_B2_3, C_B1_3, C_B1_1 and C_B2_1 at ±1%, C_B1_INV at ±5%; compare against this standardized ±5% screen without changing nominal capacitances.
3. Include summer/inverter resistors in Bassman as a separate interaction group.
4. Retain the 512-sample Monte Carlo report as the broader statistical screen; do not convert either Monte Carlo or OAT results into a guaranteed production envelope.

## Limitations
- Generic finite-GBW model only; actual TLE2074 manufacturer model remains unresolved.
- No nonlinear distortion, noise, slew, overload recovery, output-current, capacitive-load stability, crosstalk, temperature, PCB parasitic, speaker measurement or physical cabinet validation.
- This is a validated sensitivity-analysis execution, not final cabinet sign-off.
