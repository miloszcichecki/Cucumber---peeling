# Individual passive sensitivity ranking R0.1 — Twin and Bassman PEQ

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Validated GitHub Actions run: 47711336089 — SUCCESS
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47711336089
Related tolerance screen: PASSIVE_TOLERANCE_MONTE_CARLO_R0.1.md

## Method
- One-at-a-time (OAT) perturbation of every detected passive component in the complete finite-GBW exploratory network.
- 92 R/C components; each component tested at both tolerance extremes (184 ngspice perturbation runs plus nominal baseline).
- Resistors ±1%; capacitors ±5%.
- 14 response points per cabinet: 40 Hz through 10 kHz.
- Sensitivity is measured as change in output magnitude relative to nominal, in dB.
- This is local sensitivity about nominal; interactions and simultaneous corners are not represented.

## Highest Twin sensitivities
| Component | Maximum sampled deviation | Frequency | Change at 1 kHz |
|---|---:|---:|---:|
| C_TW_LP2 | 0.6712 dB | 10 kHz | 0.0171 dB |
| C_TW_HP2_2 | 0.5854 dB | 70 Hz | 0.0002 dB |
| C_TW_HP2_1 | 0.4410 dB | 40 Hz | 0.0061 dB |
| C_TW_DIPOLE | 0.3952 dB | 40 Hz | 0.0055 dB |
| C_T3_INV | 0.2785 dB | 3 kHz | 0.0107 dB |
| C_TW_LP1 | 0.2081 dB | 6 kHz | 0.0148 dB |

## Highest Bassman sensitivities
| Component | Maximum sampled deviation | Frequency | Change at 1 kHz |
|---|---:|---:|---:|
| C_B1_2 | 1.0302 dB | 40 Hz | 0.0010 dB |
| C_B2_2 | 0.8384 dB | 150 Hz | 0.0117 dB |
| C_B2_3 | 0.8246 dB | 200 Hz | 0.4573 dB |
| C_B1_3 | 0.7520 dB | 70 Hz | 0.4465 dB |
| C_B_LP2 | 0.6609 dB | 8 kHz | 0.0244 dB |
| C_B3_INV | 0.4739 dB | 4 kHz | 0.0048 dB |
| C_B1_1 | 0.4455 dB | 3 kHz | 0.4455 dB |
| C_B2_1 | 0.4455 dB | 6 kHz | 0.4450 dB |

## Engineering conclusions
- Bassman gain spread is strongly affected by the LF-network capacitor group: C_B1_3, C_B2_3, C_B1_1 and C_B2_1 each produce about 0.45 dB change at 1 kHz at their ±5% extremes.
- C_B1_2 and C_B2_2 primarily influence LF shape; C_B_LP2 and C_B3_INV influence upper-band response.
- Twin's dominant sensitivities are mainly response-shape components (LF HP chain and final LP2), with comparatively small 1 kHz gain effect in the top-ranked components.
- The next rational experiment is a tighter tolerance on the four gain-sensitive Bassman LF capacitors, then re-run Monte Carlo and compare cost impact. This is a targeted test hypothesis, not yet a production BOM decision.
- Keep current nominal values unchanged until a loaded-network corner comparison confirms the change does not compromise the target response.
- The generic finite-GBW op-amp model remains exploratory; no TLE2074-specific or physical validation is implied.

Status: OAT ranking execution PASS; Bassman sensitivity contributors identified; targeted tolerance refinement OPEN.
