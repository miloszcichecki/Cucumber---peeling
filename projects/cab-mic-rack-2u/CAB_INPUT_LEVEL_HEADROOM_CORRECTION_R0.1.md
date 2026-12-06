# CAB-FENDER input-level and internal-headroom correction R0.1

**Purpose:** immediately correct the known +15 dB nominal passband gain in the existing rounded HP1/HP2/LP4 candidate chain. This is a circuit-level gain allocation step, not a release approval of the cabinet response.

## 1. Fixed test contract for this calculation

- Input stress case: +4 dBu = 1.228 Vrms = 1.7378 Vpk.
- Source impedance assumed for the divider calculation: <= 100 ohm.
- Divider load: the following filter input is treated as high impedance.
- Nominal supply envelope to be checked: +12 V single-supply with VREF=+6 V, and +/-12 V dual-supply.
- The response chain remains the existing candidate HP1 -> HP2 -> LP4-LQ -> LP4-HQ. Its target-fit and topology limitations remain open.

The +4 dBu value is a design stress case, not a claim that the upstream rack level has already been frozen.

## 2. Add a passive input pad BEFORE HP1

Use a simple divider referenced to the signal reference (VREF in single-supply mode, 0 V in dual-supply mode):

| Ref | Value | Function |
|---|---:|---|
| RIN1 | 47.0 kOhm, 1%, THT | Series input resistor |
| RIN2 | 10.0 kOhm, 1%, THT | Shunt to signal reference |

Nominal voltage ratio:

\[
A=\frac{10}{47+10}=0.175439
\]

\[
20\log_{10}(A)=-15.1175\text{ dB}
\]

The divider input resistance is 57.0 kOhm (plus the source resistance); the divider output resistance is 8.25 kOhm. The next filter must therefore present at least 100 kOhm input resistance or be preceded by a high-input-impedance buffer. Do not connect a low-impedance Sallen-Key input directly without including its actual loading.

## 3. Recalculated nominal cascade level

The existing equal-R/C Sallen-Key candidates have passband gains set by their Q values:

| Section | Twin | Bassman |
|---|---:|---:|
| HP2 K = 3 - 1/Q | 2.23136 | 2.26632 |
| LP4-LQ K = 3 - 1/0.5412 | 1.15225 | 1.15225 |
| LP4-HQ K = 3 - 1/1.3065 | 2.23460 | 2.23460 |
| Product of active-section gains | 5.742 | 5.832 |
| Product, dB | +15.18 dB | +15.31 dB |

With RIN1/RIN2 ahead of HP1, the calculated 1 kHz total gain, including the first-order 70 Hz HP1 asymptote, is approximately:
- Twin: +0.13 dB
- Bassman: +0.27 dB

These are nominal mathematical results for the current candidate sections, not a loaded hardware measurement.

## 4. Internal peak estimates at +4 dBu

The cascade was evaluated as complex second-order transfer functions over 20 Hz–20 kHz, with HP1=70 Hz, HP2 values from CAB_FILTER_FIT_R0.1.csv and the two fourth-order Butterworth LP sections. The input divider is included. The table gives the peak absolute signal at each cumulative stage for a 1.7378 Vpk input.

| Cumulative node | Twin peak frequency | Twin peak | Bassman peak frequency | Bassman peak |
|---|---:|---:|---:|---:|
| HP1 + HP2 | 142.8 Hz | 0.856 Vpk | 146.6 Hz | 0.909 Vpk |
| + LP4-LQ | 142.8 Hz | 0.986 Vpk | 146.6 Hz | 1.048 Vpk |
| + LP4-HQ | 142.8 Hz | 2.203 Vpk | 146.6 Hz | 2.342 Vpk |

This removes the known gross internal overdrive risk from the earlier unattenuated +15 dB chain for the stated +4 dBu test case. It does **not** prove TL074 or any other device will meet the required swing, common-mode, distortion, noise or stability limits in both supply modes. The chosen op amp must still be verified with its actual macromodel and the loaded network.

## 5. Schematic connection

```
INPUT_F1 -- RIN1 47k --+-- HP1_F1 -- HP2_F1 -- LP4L_F1 -- LP4H_F1 --> OUT_F1
                      |
                    RIN2 10k
                      |
              VREF (single) / 0V (dual)

INPUT_F2 -- RIN1 47k --+-- HP1_F2 -- HP2_F2 -- LP4L_F2 -- LP4H_F2 --> OUT_F2
                      |
                    RIN2 10k
                      |
              VREF (single) / 0V (dual)
```

RIN1/RIN2 are duplicated physically for the two branches. No signal/filter component is shared between F1 and F2.

## 6. Explicit remaining blockers — not waived

1. The HP1 70 Hz corner is still a fit-boundary value, not a confirmed physical pole.
2. The presence contour and low-mid contour are not yet realized as loaded RC networks.
3. The current HP2/LP4 Sallen-Key sections are gain/Q-coupled. The pad fixes the level budget but does not make their shape an independently controllable unity-gain response.
4. The provisional target is derived from visually digitized driver charts plus a geometry scenario; it is not a measured finished-cabinet response.
5. The 47k/10k divider and filter interaction need 1% R / 5% C corner analysis and actual source/load AC analysis.
6. Op-amp macromodel validation, phase/stability, THD/noise and both supply modes remain required before release.

## 7. Engineering disposition

**ACCEPT as a gain-allocation candidate for the next loaded-cascade iteration. NOT RELEASED for fabrication.**

This correction is deliberately placed before the active cascade; a final output attenuator would not prevent internal clipping. Keep the two branches electrically independent and retain the existing target provenance/uncertainty statements.
