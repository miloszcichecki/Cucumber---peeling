# CAB-FENDER R0.5 — optimized Twin/Bassman PEQ and tolerance closure

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Basis: R3.34 LF networks and declared Bassman K-CBM geometry retained; upper-band component values re-optimized.

## 1. Why R0.5 exists

R0.4 passed its ideal full-cascade gates, but its nominal maximum errors were close to the Bassman acceptance boundary and passive tolerances widened the sampled response envelope. A continuous fit was run against the same target functions, then values were rounded to practical E96 resistor values. The R0.4 files remain unchanged as the prior baseline.

During R0.5 validation, the independent equation for the unequal-R Sallen-Key low-pass stage was corrected. The first R0.5 checker used the equal-component simplification outside its valid equal-R condition; ngspice exposed a 2.25% mismatch at 8 kHz. The nodal equation was corrected to:

`H_{LP}(s)=K/[1+s(R_2C_2+R_1C_2+(1-K)R_1C_1)+s^2R_1R_2C_1C_2]`

The R0.5 values and results below use the corrected expression. The ideal ngspice comparison is a separate CI gate.

## 2. R0.5 nominal full-band result

| Metric | Twin 2x12 | Bassman 4x10 |
|---|---:|---:|
| 1 kHz output gain | 1.00675 V/V | 1.00884 V/V |
| Full-band RMS error | 0.03718 dB | 0.05798 dB |
| Maximum absolute error | 0.16781 dB | 0.12587 dB |
| Frequency of maximum | 2.851 kHz | 126.5 Hz |

Nominal 1 kHz channel mismatch: +0.0180 dB.

Acceptance gates for the optimized ideal-equation reference: each cabinet RMS <=0.10 dB and maximum <=0.20 dB.

## 3. Optimized upper-band THT resistor values

The four resistor values per MFB branch below are ordered: R_IN / R_FB / R_GND / R_SUM.

### Twin 2x12
- T1: 11.8 kOhm / 24.9 kOhm / 3.09 kOhm / 24.9 kOhm
- T2: 16.2 kOhm / 34.0 kOhm / 825 Ohm / 35.7 kOhm
- T3: 9.53 kOhm / 18.7 kOhm / 909 Ohm / 14.3 kOhm
- T4: 7.87 kOhm / 17.0 kOhm / 464 Ohm / 38.3 kOhm
- Summer feedback: 6.19 kOhm
- Final LP2: R1 2.21 kOhm, R2 2.21 kOhm, Rg 10.5 kOhm, Rf 5.11 kOhm

### Bassman 4x10
- B1: 15.0 kOhm / 30.9 kOhm / 4.42 kOhm / 26.7 kOhm
- B2: 10.9 kOhm / 19.8 kOhm / 1.74 kOhm / 15.0 kOhm
- B3: 11.5 kOhm / 20.9 kOhm / 768 Ohm / 20.5 kOhm
- B4: 8.66 kOhm / 16.5 kOhm / 549 Ohm / 31.6 kOhm
- Summer feedback: 5.56 kOhm
- Final LP2: R1 2.64 kOhm, R2 2.61 kOhm, Rg 10.0 kOhm, Rf 5.11 kOhm

All listed nominal resistor values are practical E96 values. Existing R0.4 LF values and declared Bassman geometry are unchanged.

## 4. Candidate passive tolerance map

Deterministic independent-uniform Monte Carlo: 512 samples, seed 20261207, 2,001 log-spaced frequency points per cabinet.

| Component class | Quantity | Candidate tolerance |
|---|---:|---:|
| Critical summer/inverter, LF/LP2 gain-setting and divider resistors | 28 | ±0.1% |
| MFB branch R_IN/R_FB/R_GND resistors | 24 | ±0.5% |
| Remaining resistors | 15 | ±1% |
| LF/LP2 capacitors and selected high-sensitivity MFB capacitors | 23 | ±1% |
| Remaining MFB capacitors | 3 | ±2.5% |

### 512-sample results

| Metric | Twin | Bassman |
|---|---:|---:|
| RMS error p50 | 0.0663 dB | 0.0899 dB |
| RMS error p95 | 0.1068 dB | 0.1309 dB |
| RMS error p99 | 0.1241 dB | 0.1574 dB |
| RMS error maximum | 0.1453 dB | 0.1783 dB |
| Maximum absolute error p50 | 0.1972 dB | 0.2156 dB |
| Maximum absolute error p95 | 0.2823 dB | 0.3210 dB |
| Maximum absolute error p99 | 0.3200 dB | 0.3493 dB |
| Maximum absolute error in 512 samples | 0.3841 dB | 0.3740 dB |

- Samples meeting Twin tolerance gate RMS <=0.15 dB / max <=0.40 dB: 512/512.
- Samples meeting Bassman tolerance gate RMS <=0.20 dB / max <=0.65 dB: 512/512.
- Inter-channel 1 kHz gain mismatch: p95 +0.0725 dB; p99 +0.0898 dB; sampled range -0.0751 to +0.0959 dB.
- 1 kHz gain deviation from each cabinet's nominal: Twin -0.0455 to +0.0375 dB; Bassman -0.0859 to +0.0858 dB.

## 5. Interpretation and limits

R0.5 materially improves nominal fit and leaves sampled passive-tolerance margin. The tolerance map is a practical THT candidate, not an exhaustive simultaneous-corner proof. The Monte Carlo uses independent uniform tolerances; it does not model correlated lots, temperature coefficients, aging, speaker spread or PCB parasitics.

The R0.5 focused GitHub Actions run 47723381418 completed successfully. It executed:
1. the 2,001-point independent equation gate;
2. the complete ideal R0.5 ngspice deck against its analytic equations (Twin max deviation 0.1920%; Bassman 0.0831%);
3. the 512-sample tolerance script (512/512 pass for both cabinets);
4. the complete 20-channel TI SLOJ114 Level-2 TLE2074 cascade at +/-12 V (Twin max deviation 0.0182 dB; Bassman 0.0077 dB).

Transient/headroom, phase-margin, noise/distortion, package crosstalk, thermal and physical acoustic measurements remain separate gates.
