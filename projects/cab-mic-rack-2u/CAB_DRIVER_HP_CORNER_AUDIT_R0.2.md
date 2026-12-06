# CAB-FENDER LF Sallen–Key corner audit R0.2

**Scope:** CAB-F1 Twin Reverb 2×12 Jensen C12N and CAB-F2 Tweed Bassman 5F6-A 4×10 Jensen P10R only. This report does not cover any other cabinet card or the separate MIC subsystem.

**Parent revision:** branch `feature/cab-mic-rack-2u`, previous HEAD `d73f1123e5a68ddfc7c1b7d89fccb5604112ca1c`.

## 1. Audit finding

The existing candidate networks in `CAB_DRIVER_HP_SYNTHESIS.csv` are internally consistent at nominal values:

- C12N: R1 = R2 = 14.0 kΩ, C1 = C2 = 100 nF, Rg = 10.0 kΩ, Rf = 10.2 kΩ.
- P10R: R1 = R2 = 16.5 kΩ, C1 = C2 = 100 nF, Rg = 10.0 kΩ, Rf = 13.8 kΩ.

For the equal-component Sallen–Key high-pass:
`K = 1 + Rf/Rg`, `f0 = 1/(2πRC)`, and `Q = 1/(3-K)`.

The prior `CAB_DRIVER_HP_TOLERANCE.csv` varied only Rf/Rg when calculating Q. It did not include independent tolerances of R1, R2, C1 and C2. That understated the worst-case Q spread. This revision replaces that partial calculation with all 64 independent component corners.

## 2. General unequal-component equations

For the exact ideal-op-amp topology in `CAB_DRIVER_HP_AC_TEST.cir`, with an ideal zero-ohm source, the transfer denominator is:

`D(s) = s² R1 R2 C1 C2 + s[R1(C1+C2) + R2 C2(1-K)] + 1`

Therefore:

- `f0 = 1 / (2π √(R1 R2 C1 C2))`
- `Q = √(R1 R2 C1 C2) / [R1(C1+C2) + R2 C2(1-K)]`

These equations reduce to the equal-component expressions above when R1 = R2 and C1 = C2.

## 3. Full independent tolerance results

Corner set: R1, R2, Rg and Rf independently ±1%; C1 and C2 independently ±5%. All 2⁶ = 64 combinations were evaluated.

| Metric | C12N | P10R |
|---|---:|---:|
| Nominal f0 | 113.682 Hz | 96.458 Hz |
| f0 minimum | 107.197 Hz | 90.955 Hz |
| f0 maximum | 120.874 Hz | 102.560 Hz |
| Nominal Q | 1.0204 | 1.6129 |
| Q minimum | 0.9250 | 1.3355 |
| Q maximum | 1.1395 | 2.0510 |

The previous partial Q ranges (C12N 0.9998–1.0423; P10R 1.5448–1.6888) are superseded. They considered only Rf/Rg variation with the equal R/C assumption held exact.

## 4. AC shape pre-check

A separate complex nodal calculation was made for the candidate topology with the testbench's 100 Ω source resistance and 100 kΩ output load. Each response was normalized to its high-frequency passband, so the figures below describe shape rather than absolute stage gain.

| Metric | C12N | P10R |
|---|---:|---:|
| Nominal peak above normalized passband | +1.325 dB | +4.507 dB |
| Nominal peak frequency | 158.8 Hz | 107.7 Hz |
| 64-corner minimum peak | +0.789 dB | +3.100 dB |
| 64-corner maximum peak | +2.011 dB | +6.399 dB |
| Nominal closed-loop gain K | 2.02 (+6.11 dB) | 2.38 (+7.53 dB) |

The P10R candidate is particularly sensitive to component mismatch because its intended Q is high. The Sallen–Key stage also has a passband gain substantially above unity; downstream normalization/level allocation has not been designed.

## 5. What this does and does not prove

**Established by this audit:**
- the nominal component arithmetic is consistent with the ideal equal-RC Sallen–Key equations;
- the full independent tolerance corners produce materially wider Q ranges than the previous file reported;
- the P10R candidate has pronounced low-frequency peaking and should not be accepted as a final CAB-F2 response-shaping block without target fitting.

**Not established:**
- ngspice nominal AC execution has since passed; see [CAB_DRIVER_HP_SPICE_AC_RESULTS_R0.1.md](CAB_DRIVER_HP_SPICE_AC_RESULTS_R0.1.md). This does not constitute a complete CAB or hardware validation;
- the 100 Ω / 100 kΩ testbench assumptions are not yet approved rack interface specifications;
- no op-amp model, real supply rails, finite bandwidth, output swing, noise, THD or stability have been validated;
- no cabinet-level response has been established from the driver T/S parameters alone;
- no component values are approved for the final CAB card.

This is an analytical pre-check, **not** an SPICE PASS and not a complete cabinet simulation. The C12N/P10R driver-only block must remain separate from any later cabinet/baffle correction. Microphone response, placement, distance and axis behavior remain excluded from CAB.

## 6. Next engineering gate

Before adding more filter sections, execute the existing `CAB_DRIVER_HP_AC_TEST.cir` in ngspice and compare its output with the analytical response. Then freeze the source/load and signal-level assumptions. Only after that should the driver baseline be combined with a defensible, explicitly provisional cabinet model for each of the two Fender profiles.
