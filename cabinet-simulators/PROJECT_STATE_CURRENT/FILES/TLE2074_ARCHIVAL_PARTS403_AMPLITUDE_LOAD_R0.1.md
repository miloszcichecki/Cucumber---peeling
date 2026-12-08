# TLE2074 archival PARTS 4.03 transient amplitude/load diagnostic R0.1

Date: 2026-12-06
Workflow run: 47715411171 — SUCCESS
Run URL: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47715411171
Runner: validate_tle2074_parts403_amplitude_r01.py
Model: TLE2074_TI_LEGACY_PARTS_R4.03_R0.1.lib
Supply: ±12 V

## 1. Transient input amplitude sweep
Follower with 100 kΩ load, 1 kHz sine:
| Input | Output peak (approx.) | Measured gain |
|---:|---:|---:|
| 0.1 Vpk | ±0.1000 V | 0.99998 |
| 0.5 Vpk | ±0.5000 V | 0.99998 |
| 1.0 Vpk | ±1.0000 V | 0.99998 |
| 2.0 Vpk | ±2.0000 V | 0.99998 |
| 4.0 Vpk | ±3.9999 V | 0.99998 |
| 6.0 Vpk | ±5.9999 V | 0.99998 |
| 8.0 Vpk | ±7.9999 V | 0.99998 |
| 10.0 Vpk | ±9.9998 V | 0.99998 |
| 10.5 Vpk | ±10.4998 V | 0.99998 |

## 2. Output-load sweep
At 1 Vpk input:
| Load | Output peak | Measured gain |
|---:|---:|---:|
| 100 kΩ | ±1.0000 V | 0.99998 |
| 10 kΩ | ±1.0000 V | 0.99998 |
| 2 kΩ | ±1.0000 V | 0.99998 |
| 1 kΩ | ±1.0000 V | 0.99998 |

## 3. Interpretation
- The archival model completes the transient sweep without numerical failure and remains linear for the tested conditions.
- It shows negligible droop for 1 Vpk into 1 kΩ in this simplified follower setup.
- It also remains linear to 10.5 Vpk at ±12 V in the simulation. This should NOT be interpreted as proof of actual TLE2074 headroom: the model's output swing/clipping behaviour is insufficiently constrained for production headroom sign-off, especially compared with TI's typical output headroom figures.
- The model is useful as an independent AC topology cross-check, but not a trusted model for clipping, output-current limit, distortion, overload recovery or modern production spread.

## 4. Model provenance and limits
- Public archived PARTS Release 4.03 TLE2074.LIB copy, header dated 1994, revision N/A, nominal ±15 V.
- Not checksum-verified against TI SLOJ114.ZIP.
- Single-channel only; no quad package crosstalk/shared thermal effects.
- No physical measurement.

## 5. Decision
Keep the archival model as a small-signal AC cross-check only. Do not use its large-signal linearity as a design target. Device-level headroom, current, distortion, noise, slew and stability must be verified from authoritative manufacturer data and/or hardware measurements.
