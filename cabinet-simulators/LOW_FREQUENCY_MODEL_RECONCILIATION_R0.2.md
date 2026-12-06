# CAB FENDER — corrected low-frequency model reconciliation R0.2

**Status:** analytical targets reconciled; ideal-op-amp component networks independently checked by dense numerical AC calculation. This is not a hardware validation or a full-band cabinet-simulator PASS.

## 1. Correction made

The previous acoustic target table did not correspond to the mathematical transfer functions written in the same design basis. The discrepancy was not a simple global gain error. The Bassman low-frequency values in the old table understated the vented-box response peak and the Twin values were systematically offset.

The authoritative low-frequency target is now generated directly from the equations below, normalized to each channel's own magnitude at 1 kHz. The corrected values replace the old 20 Hz–1 kHz table in ACOUSTIC_MODEL_BASIS_R0.1.md.

## 2. Authoritative target equations

### Twin Reverb 2×12

Dipole envelope:
`H_1(s)=s/(s+2π·109.18)`

C12N free-air resonance:
`H_2(s)=s²/(s²+(2π·113/1.02)s+(2π·113)²)`

Combined target:
`H_T(s)=H_1(s)·H_2(s)`

### Bassman 4×10

The Small fourth-order vented-box transfer replaces the free-air P10R high-pass; do not cascade a second free-air resonance. Its coefficients are derived from Fs, Qts, QL, Fb/Fs and alpha using Small's published equations (Eq. 57 and coefficient equations); see https://aes.org/publications/elibrary-page/?id=1967 and https://www.speakerbench.com/doc/alignment_theory.html:
`H_B(x)=x⁴/(x⁴+0.809450x³+3.887893x²+0.717894x+1)`

where `x=s/(2π·88.090862)`, derived from Fs=97 Hz and Fb/Fs=80/97. QL=7 and Vb=75.4 L remain provisional assumptions.

For both channels:
`Target_dB(f)=20log10(|H(j2πf)|/|H(j2π·1000)|)`.

## 3. Corrected checkpoint table

| Frequency | Twin target | Bassman target |
|---:|---:|---:|
| 20 Hz | −44.83 dB | −50.00 dB |
| 26 Hz | −38.00 dB | −39.49 dB |
| 40 Hz | −26.79 dB | −18.49 dB |
| 50 Hz | −21.00 dB | −9.44 dB |
| 70 Hz | −12.42 dB | −8.81 dB |
| 80 Hz | −9.21 dB | −7.27 dB |
| 100 Hz | −4.57 dB | −3.36 dB |
| 113 Hz | −2.70 dB | −0.54 dB |
| 150 Hz | −0.50 dB | +7.77 dB |
| 169 Hz | −0.19 dB | +9.64 dB |
| 200 Hz | −0.01 dB | +7.52 dB |
| 250 Hz | +0.05 dB | +4.34 dB |
| 500 Hz | +0.02 dB | +0.76 dB |
| 1 kHz | 0.00 dB | 0.00 dB |

The Bassman model's 169 Hz peak is +9.64 dB relative to 1 kHz. It is intentionally retained rather than flattened.

## 4. Independent component-network calculation

The standard-library implementation is committed as `validate_lf_dense.py`. It reconstructs the target equations from the stated driver and enclosure parameters, then compares them with the R0.4 ideal-op-amp component-network transfer functions on 2,001 logarithmically spaced points. The automated GitHub Actions workflow now runs this check with limits of 0.20 dB (Twin) and 0.10 dB (Bassman).

The R0.4 component networks were evaluated from their actual ideal-op-amp transfer functions on a 2,001-point logarithmic sweep from 20 Hz to 1 kHz and compared with the equations above, with both curves normalized at 1 kHz.

| Path | Maximum absolute error | Frequency of maximum error |
|---|---:|---:|
| Twin R0.4 | 0.187 dB | 58.3 Hz |
| Bassman R0.4 | 0.040 dB | 142.8 Hz |

Twin calculation uses the actual 31 kΩ/47 nF first-order stage, 63.4 kΩ/22 nF Sallen-Key stage, gain K=2.02 (Q=1.0204), and loaded output divider (9.09 kΩ series, 10 kΩ shunt in parallel with 100 kΩ load).

Bassman calculation uses the actual R0.4 MFB sections:
- 56 nF × 3, 5.70 kΩ, 640 kΩ;
- 33 nF × 3, 3.43 kΩ, 249 kΩ.

This confirms the existing R0.4 LF networks approximate the corrected mathematical targets within 0.2 dB over 20 Hz–1 kHz in ideal-op-amp analysis. It supersedes the earlier discrepancy report's suggestion that the circuit vectors were inherently the wrong target; the error was in the old acoustic checkpoint table.

## 5. What this closes — and what it does not

**Closed for the mathematical LF block:**
- one consistent normalization reference (1 kHz);
- explicit equations for both paths;
- corrected target checkpoints in the acoustic basis document;
- independent dense 2,001-point ideal-network comparison.

**Still open:**
- The new dense ideal-network check is analytic and automated; a dense ngspice export/vector comparison remains a separate future improvement;
- 1.5–10 kHz PEQ features remain analytical fits only; no physical active topology yet;
- actual op-amp macromodel on shared ±12 V rails, common-mode/swing, GBW, stability, noise and transient tests;
- Bassman enclosure net volume, slot end correction, port velocity and excursion;
- full 20 Hz–20 kHz circuit validation, channel matching, full tolerance corners;
- complete schematic, BOM, PCB layout and manufacturing outputs.

No hardware or fabrication readiness is claimed by this checkpoint.
