# RESTORE POINT R3.4 — individual passive sensitivities ranked; Bassman LF gain-sensitive capacitors identified

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous checkpoint: RESTORE_POINT_R3.3_2026-12-06.md
Validated workflow run: 47711336089 — SUCCESS
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47711336089
Detailed report: PASSIVE_COMPONENT_SENSITIVITY_R0.1.md
Tolerance screen: PASSIVE_TOLERANCE_MONTE_CARLO_R0.1.md

## New files
- `run_passive_sensitivity_r01.py`: one-at-a-time component perturbation runner.
- `PASSIVE_COMPONENT_SENSITIVITY_R0.1.md`: ranked results and engineering interpretation.
- CI workflow now runs both Monte Carlo and one-at-a-time sensitivity analysis.

## Confirmed execution
- 92 passive components individually perturbed at both tolerance extremes.
- 184 ngspice perturbation runs plus nominal reference.
- Both complete cabinet PEQ networks evaluated at 14 response points.
- Complete CI run 47711336089: SUCCESS.

## Key findings
Twin highest sampled sensitivities:
- C_TW_LP2: 0.6712 dB at 10 kHz.
- C_TW_HP2_2: 0.5854 dB at 70 Hz.
- C_TW_HP2_1: 0.4410 dB at 40 Hz.
- C_TW_DIPOLE: 0.3952 dB at 40 Hz.
- The highest listed Twin components have small 1 kHz gain effect (≤0.0171 dB).

Bassman highest sampled sensitivities:
- C_B1_2: 1.0302 dB at 40 Hz.
- C_B2_2: 0.8384 dB at 150 Hz.
- C_B2_3: 0.8246 dB at 200 Hz; 0.4573 dB at 1 kHz.
- C_B1_3: 0.7520 dB at 70 Hz; 0.4465 dB at 1 kHz.
- C_B_LP2: 0.6609 dB at 8 kHz.
- C_B1_1 and C_B2_1: about 0.445 dB at 1 kHz.

## Engineering decision
- Bassman gain spread is materially influenced by the LF capacitor group, particularly C_B1_1, C_B1_3, C_B2_1 and C_B2_3.
- Next experiment: selectively tighten tolerance on those gain-sensitive capacitors and rerun Monte Carlo, while keeping nominal capacitance values unchanged.
- Also test C_B1_2 and C_B2_2 separately for LF shape sensitivity, and C_B_LP2 for upper-band shape.
- Do not yet freeze capacitor grades or BOM; compare cost and availability of suitable tighter-tolerance film parts.
- Preserve the nominal ideal and finite-GBW decks unchanged.
- Sensitivity is local OAT, not a simultaneous corner proof. The generic op-amp macro remains exploratory, not a TLE2074-specific model.

## Preserved scope
- One physical card, two independent modules only: Twin Reverb 2x12 C12N open/semi-open and Tweed Bassman 5F6-A 4x10 P10R enclosure response.
- Shared ±12 V / 0 V rails; THT passives preferred.
- No selector/buffer redesign, mic modelling, or additional cabinet families.
- No final hardware/BOM/PCB claim.

Status: component sensitivity ranking PASS; targeted tolerance refinement is next; both cabinet modules remain unfinished.
