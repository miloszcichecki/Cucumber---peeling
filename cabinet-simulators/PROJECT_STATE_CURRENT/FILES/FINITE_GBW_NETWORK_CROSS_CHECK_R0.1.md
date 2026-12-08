# FINITE-GBW NETWORK CROSS-CHECK R0.1

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Simulation: ngspice 45.2 via GitHub Actions
Run: 47710740749 — SUCCESS
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47710740749

## What was simulated
Both complete, electrically independent cabinet PEQ networks were copied from the preserved ideal R0.3 deck and all 20 ideal amplifier elements were replaced by finite-GBW generic op-amp macromodel instances:
- Twin: 10 amplifier channels.
- Bassman: 10 amplifier channels.
- Model parameters: A0=100,000 (100 dB), dominant pole 100 Hz, GBW approximately 10 MHz, Rout=25 ohm, rail clamps at +/-12 V.
- Two unity VCVS splitter/output elements were explicitly converted to closed-loop voltage followers; the first attempt incorrectly left them open-loop and saturated. That failed run was retained in CI history; the corrected run passes.

## Numerical result
28 amplitude checkpoints were compared per full network against ideal VCVS R0.3:
- Twin: maximum deviation across 40 Hz–10 kHz = 0.0101 dB.
- Bassman: maximum deviation across 40 Hz–10 kHz = 0.0246 dB (at 4 kHz).
- Overall worst deviation = 0.0246 dB.
- Acceptance gate = 0.75 dB at each checkpoint.
- Result: PASS for this generic linear finite-GBW sensitivity model.

Selected measured amplitudes (V/V, 1 V AC input):
| Frequency | Twin | Bassman |
|---:|---:|---:|
| 40 Hz | 0.041645 | 0.104008 |
| 100 Hz | 0.541429 | 0.591913 |
| 150 Hz | 0.877392 | 2.130976 |
| 1 kHz | 1.011255 | 1.030742 |
| 2 kHz | 1.313887 | 1.130156 |
| 4 kHz | 1.488251 | 0.781423 |
| 10 kHz | 0.447242 | 0.296753 |

The full ideal-to-finite differences are retained in the Actions artifact/log for run 47710740749.

## What this PASS means
The topology and passive-value implementation are not materially altered by a generic linear 10 MHz finite-GBW amplifier approximation over the sampled audio band. It is a useful bridge between ideal VCVS validation and real-device validation.

## What this PASS does NOT mean
This generic model is not a TLE2074 manufacturer model. It does not model realistic:
- input/output noise,
- THD and nonlinear distortion,
- slew rate,
- input common-mode and differential limits,
- output current limit and load-dependent swing,
- overload recovery,
- capacitive-load stability,
- supply rejection / rail coupling,
- temperature, production spread or quad package crosstalk.

The legacy TLE2074 Boyle transcription still has an unresolved discrepancy between the literal Figure 72 coefficient and the empirically adjusted ngspice-compatible coefficient. It must not be used to claim device-level signoff.

## Design consequence
Do not retune either cabinet's PEQ values on the basis of this test. Preserve ideal R0.3 and the current component values. Next gate is passive tolerance sensitivity (at least resistor and capacitor corners), then a manufacturer-validated active-device model or independently characterized alternative. Final BOM/PCB remains blocked until those gates close.
