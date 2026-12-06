# Bassman upper-band capacitor procurement candidate R1.3 — WIMA FKP2 ±2.5%

Date: 2026-12-06
Workflow run: 47714613345 — SUCCESS
Run URL: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47714613345
Runner: run_passive_tolerance_mc_r13.py
OAT runner: run_passive_gain_sensitivity_r14.py
Monte Carlo: 512 deterministic samples, seed 20261206, 92 passives, 14 frequencies/cabinet, 14,336 checkpoints.

## Candidate part
- Manufacturer: WIMA
- MPN: FKP2D021001I00HSSD
- Capacitance: 10 nF
- Tolerance: ±2.5%
- Dielectric: polypropylene film/foil
- Voltage: 100 VDC / 63 VAC
- Mounting: THT radial, 5 mm lead spacing
- Temperature: −55°C to +100°C
- Five positions: C_B1_OUT, C_B2_INV, C_B2_OUT, C_B3_OUT, C_B4_OUT.
- Distributor evidence:
  - Mouser Europe listing reports 1,464 pcs in stock; €0.815 each at qty 1, €0.551 each at qty 10.
  - Reichelt listing reports €0.31 gross each and "ab Lager" at time of lookup.
  - Availability/prices are snapshots and must be refreshed before purchase.

## Tolerance candidate map
- General resistors ±1%.
- Selected critical Twin/Bassman summer/inverter/LF-divider resistors ±0.1%.
- General capacitors ±5%.
- Selected Twin/Bassman LF capacitors and C_B1_INV ±1%.
- The five added Bassman upper-band 10 nF capacitors above use the WIMA FKP2 ±2.5% grade.

## 512-sample comparison

| Metric | Bassman expanded 1% cap map | WIMA FKP2 2.5% cap map |
|---|---:|---:|
| Full response envelope | −0.651 to +0.636 dB | **−0.651 to +0.657 dB** |
| 1 kHz gain range | −0.279 to +0.302 dB | −0.290 to +0.315 dB |

Twin is unchanged in both candidate runs:
- Full response envelope −0.640 to +0.633 dB.
- 1 kHz gain range −0.155 to +0.189 dB.

Worst sampled Bassman point with the 2.5% candidate: +0.657 dB at 4 kHz (sample 380); lower envelope −0.651 dB. The 1% candidate gave +0.636 dB at the same sample/point. The 2.5% grade therefore costs only 0.021 dB on the sampled positive tail while offering a practical THT part with documented availability.

## OAT sensitivity with WIMA 2.5% grade
- 92 passives, 184 perturbation simulations plus nominal.
- C_B3_OUT: 0.1814 dB maximum response shift at 4 kHz for ±2.5%.
- C_B2_OUT: 0.1478 dB maximum response shift at 4 kHz for ±2.5%.
- C_B1_OUT: 0.0251 dB at 1 kHz; maximum 0.0699 dB at 2 kHz.
- C_B2_INV: 0.0106 dB at 1 kHz; maximum 0.0782 dB at 3 kHz.
- C_B4_OUT remains in the selected ±2.5% group.

## Engineering decision
- Prefer the WIMA FKP2 ±2.5% candidate over an obsolete/not-for-new-design 1% film capacitor option.
- Provisionally adopt five WIMA FKP2D021001I00HSSD parts for the Bassman upper-band network, pending final stock/price refresh and mechanical footprint check.
- Do not change any nominal capacitance values.
- No further tightening of these five caps is justified by the present 512-sample comparison.

## Limitations
- Monte Carlo is deterministic random independent uniform sampling, not exhaustive all-component simultaneous worst-case proof.
- Generic finite-GBW amplifier approximation only, not authenticated TLE2074 manufacturer model.
- No correlated lots, temperature coefficients, aging, nonlinear behaviour or speaker/cabinet production spread.
- No physical cabinet response measurement, final PCB parasitic model or hardware test.
