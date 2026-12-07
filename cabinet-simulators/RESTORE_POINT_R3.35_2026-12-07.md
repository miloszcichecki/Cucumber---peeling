# RESTORE POINT R3.35 — practical passive tolerances and validation status

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Parent checkpoint: R3.34 (`26bca57ec5566e479feb3a100be77b175b4655c4`)

## Procurement/tolerance decision
Use ordinary Poland-available parts; do not require hand-selected values or special-order quantities:
- Resistors: 1%, E12/E24 values, THT where practical.
- LF film capacitors: 5% as the normal procurement grade.
- Do not require 0.1% resistors, 1% film capacitors, or matched capacitor pairs.
- Accept approximately 1 dB as the practical acoustic-response target; do not spend money to remove sub-dB deviations that are not reliably meaningful in the cabinet context.
- Preserve electrical safety, amplifier stability, driver protection and thermal limits as hard constraints independent of the acoustic dB allowance.

## New calculation: LF passive tolerance screen
A reproducible 512-draw Monte Carlo screen was run for each revised LF block. Frequency grid: 501 logarithmic points, 20 Hz–1 kHz. Each resistor was varied independently by ±1%; each of the three LF film capacitors was varied independently by ±5%. The output divider includes its 100 kΩ load. Each realization is normalized at 1 kHz and compared with its declared nominal LF target.

| Metric | Twin 2x12 | Bassman 4x10 |
|---|---:|---:|
| Median RMS error | 0.226 dB | 0.285 dB |
| 95th-percentile RMS error | 0.534 dB | 0.609 dB |
| Median maximum absolute error | 0.408 dB | 0.612 dB |
| 95th-percentile maximum absolute error | 0.850 dB | 1.196 dB |
| 99th-percentile maximum absolute error | 1.020 dB | 1.382 dB |
| Largest observed maximum error in 512 draws | 1.117 dB | 1.618 dB |
| Draws exceeding 1.0 dB maximum error | 1.37% | 12.89% |

Interpretation:
- Twin LF is comfortably inside approximately ±1 dB for nearly all tested ordinary-part combinations.
- Bassman LF has a wider spread around the 80–100 Hz transition; with ordinary 5% capacitors, 87.1% of tested draws remain within 1 dB and 95% remain within about 1.20 dB.
- This is a practical tolerance screen, not a reason to require selected capacitors. The user explicitly prioritizes common single-piece procurement over chasing laboratory precision.
- This screen covers LF blocks only; it does not claim full-cascade tolerance closure.

## Nominal analytical results preserved from R3.34
- Twin LF 20 Hz–1 kHz: RMS 0.00517 dB, max 0.00971 dB.
- Twin full cascade 20 Hz–20 kHz: RMS 0.11901 dB, max 0.33327 dB.
- Bassman LF 20 Hz–1 kHz: RMS 0.08229 dB, max 0.13952 dB.
- Bassman full cascade 20 Hz–20 kHz: RMS 0.19192 dB, max 0.61784 dB.
- Bassman reference remains TAD K-CBM two-part-open geometry convention; do not reinstate the withdrawn 75.4 L vented model.

## Validation errors / unresolved items
1. The independent Python validator and the combined `.cir` deck are not yet demonstrated to agree by an actual ngspice execution. The report's ideal-equation PASS is not an ngspice PASS.
2. The GitHub Actions runs observed for commits `b0600d4`, `bf95d50` and `fea4b22` are named “CAB FENDER ngspice driver-array validation”; they do not prove that the complete Twin/Bassman cascade deck was executed.
3. No authenticated TLE2074AIN +/-12 V full-cascade simulation is established.
4. Real-device headroom/common-mode, loaded output, phase margin/capacitive-load stability, slew/transient, noise/distortion, current/thermal checks remain open.
5. The Bassman rear opening/panel dimensions remain unpublished/unmeasured; the declared 0.5334 m effective dipole scale is a documented design convention, not a physical measurement.

## Next sequence
1. Fix and run the complete R0.4 deck in ngspice; compare its complex output vectors against the independent equation checker. Treat parser/vector/name mismatches as blockers, not as acoustic deviations.
2. Run the authenticated TLE2074AIN model on +/-12 V and close loaded gain/phase and stability.
3. Run full-cascade practical tolerance screen using the agreed 1% resistor / 5% film-capacitor procurement grades.
4. Only then freeze schematic, priced Poland-available THT BOM and 60 x 90 mm PCB/DRC.

## Release status
Nominal analytical response: PASS (ideal equations only).
LF practical tolerance screen: PASS for the agreed practical procurement philosophy, with Bassman spread explicitly disclosed.
ngspice full-cascade validation: OPEN.
Finite-device validation: OPEN.
Fabrication release: NOT AUTHORIZED.
