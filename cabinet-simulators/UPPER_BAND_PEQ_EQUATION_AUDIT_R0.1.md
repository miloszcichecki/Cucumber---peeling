# CAB FENDER — upper-band PEQ equation audit R0.1

**Date:** 2026-12-06  
**Parent baseline:** restore point R0.6, commit `cd78b7ba5a38c6f624a9df4b5e99838d95005556`  
**Status:** discrepancy identified; analytical PEQ fit is NOT independently reproducible from the published equation and gain table. No baseline circuit values changed.

## Scope

Twin Reverb 2×12 and Tweed Bassman 5F6-A 4×10 only. This audit checks the transfer-function convention published in `FULL_BAND_TARGET_RECONCILIATION_R0.1.md` against its own tabulated PEQ gains and seven upper-band target points.

## Equation as published

The report states, for each peaking section:

`H(s) = (s² + (A/Q)·ω₀·s + ω₀²) / (s² + (1/Q)·ω₀·s + ω₀²)`

with `A = 10^(GdB/40)`.

At the section centre frequency, `s=jω₀`, the magnitude is exactly `|H(jω₀)|=A`. Therefore the centre-frequency gain in dB is:

`20·log10(A) = GdB/2`

not `GdB`. This is a factor-of-two ambiguity in the stated gain convention.

## Independent cascade check

The four published PEQ sections and final second-order low-pass were evaluated literally using the published equation, then normalized to the cascade magnitude at 1 kHz. Errors are model minus target at 1.5, 2, 3, 4, 6, 8 and 10 kHz.

| Path | Recomputed RMS error | Previously reported RMS |
|---|---:|---:|
| Twin | 0.483 dB | 0.117 dB |
| Bassman | 0.712 dB | 0.181 dB |

### Twin checkpoints

| Frequency | Recomputed normalized | Target | Error |
|---:|---:|---:|---:|
| 1.5 kHz | +0.979 | +1.21 | −0.231 |
| 2 kHz | +1.808 | +2.47 | −0.662 |
| 3 kHz | −0.585 | −0.11 | −0.475 |
| 4 kHz | +2.844 | +3.32 | −0.476 |
| 6 kHz | −0.030 | +0.45 | −0.480 |
| 8 kHz | −4.506 | −4.03 | −0.476 |
| 10 kHz | −7.781 | −7.30 | −0.481 |

### Bassman checkpoints

| Frequency | Recomputed normalized | Target | Error |
|---:|---:|---:|---:|
| 1.5 kHz | +0.996 | +1.92 | −0.924 |
| 2 kHz | +0.846 | +1.15 | −0.304 |
| 3 kHz | +1.444 | +2.27 | −0.826 |
| 4 kHz | −3.396 | −2.71 | −0.686 |
| 6 kHz | −3.681 | −3.00 | −0.681 |
| 8 kHz | −8.095 | −7.34 | −0.755 |
| 10 kHz | −11.399 | −10.75 | −0.649 |

## Engineering disposition

1. Preserve R0.6 and all R0.4 low-frequency networks unchanged.
2. Do not convert the published PEQ gain table into components yet.
3. Reconcile the peaking-section convention explicitly. If `GdB` is intended to mean the actual centre gain, use a mathematically consistent numerator/denominator parameterization and refit the section gains; do not simply double the values without refitting the complete cascade.
4. Re-run the full seven-point fit and dense 1.5–20 kHz comparison with a reproducible script.
5. Only after the analytical fit reproduces should a physical active-filter topology and THT component values be selected.

This is an equation/fit audit only. It is not a circuit, hardware, acoustic-cabinet, or full-band validation PASS.
