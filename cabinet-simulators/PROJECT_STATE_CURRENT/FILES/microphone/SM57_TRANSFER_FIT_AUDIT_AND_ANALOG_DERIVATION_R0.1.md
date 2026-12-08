# SM57 — transfer-fit audit and analog realization derivation R0.1

Date: 2026-12-07
Basis: `SM57_ON_AXIS_CHARACTERIZATION_R0.1.md`, `SM57_ON_AXIS_DIGITIZED_APPROX_R0.1.csv`
Status: mathematical fit independently recalculated; practical circuit topology derived, not yet SPICE-validated.

## 1. Independent numerical check of the stored fit

The four stored sections were evaluated directly as complex transfer functions at every digitized frequency:

```
H(s) = 0.969386966 · H_HP(s) · H_PK1(s) · H_PK2(s) · H_LP(s)
```

Using the 22 points from 40 Hz through 15 kHz (the published nominal response band):
- RMS error = **0.4615 dB**.
- Maximum absolute error = **0.9635 dB**, at 9 kHz.
- Normalization at 1 kHz = **0.000 dB** to rounding.

Including the extra 18 kHz point (outside Shure's stated 40 Hz–15 kHz response band):
- RMS error = **0.7345 dB**.
- Error at 18 kHz = **+2.78 dB** (the fitted curve is less attenuated than the approximate graph read-off).

The previously quoted 0.73 dB RMS is therefore correct only for the 23-point set including the out-of-band 18 kHz point. For the stated 40 Hz–15 kHz band, the correct RMS is about **0.46 dB**. This is fit-to-digitization error, not microphone accuracy or manufacturing tolerance.

## 2. Peaking sections have a useful dry-plus-bandpass form

Each fitted peaking section is:

```
Hpk(s) = (s² + an·s + w0²) / (s² + ad·s + w0²)
       = 1 + (an-ad)·s / (s² + ad·s + w0²)
```

Thus each section is exactly a unity dry path plus a scaled second-order band-pass contribution. This is a practical analog realization target: create a band-pass response and sum it in phase with the dry signal. The following gains are the required band-pass peak contributions when the band-pass block itself is normalized to unity at its centre frequency.

| Section | Centre frequency | Denominator Q | BPF contribution at centre | Resulting peak |
|---|---:|---:|---:|---:|
| Peak 1 | 5.360 kHz | 1.3335 | 1.3355× | +7.368 dB |
| Peak 2 | 10.513 kHz | 3.7553 | 0.6032× | +4.100 dB |

The peak contribution is not a separate EQ boost added to the total system after the fact. It is the exact numerator/denominator decomposition of the stored transfer function.

## 3. Remaining HP and LP targets

- Input high-pass: first order, pole 812.868 rad/s, (f_c=129.37) Hz.
- Final low-pass: first order, pole 62,831.855 rad/s, (f_c=10.000) kHz.
- Overall normalization: 0.969386966 (−0.270 dB).

These can be implemented with RC networks and buffering, but their loading and interaction with the two active peaking sections must be included in the physical-circuit AC simulation.

## 4. Practical implementation direction

Preferred first circuit candidate:
1. Buffered input.
2. First-order high-pass.
3. Peak 1 as a band-pass block plus in-phase dry summing.
4. Peak 2 as a separate band-pass block plus in-phase dry summing.
5. First-order low-pass.
6. Final level trim / output buffer.

The band-pass blocks should be designed as real active filters on ±12 V, not ideal E sources. Each stage must be checked with the selected op-amp macromodel for:
- actual centre frequency and Q;
- amplitude and phase at the summing point;
- loading between stages;
- output swing at the maximum cabinet-simulator level;
- noise and stability;
- component tolerance spread using obtainable E24/E96 values.

No production resistor/capacitor values are assigned in this note. They must come from a chosen realizable topology and be validated in SPICE; the transfer coefficients above are targets, not a BOM.

## 5. Explicit status

- Mathematical transfer fit: **PASS**, with corrected in-band statistic above.
- Behavioural ngspice XSPICE deck execution: **OPEN**.
- Physical active-filter circuit: **OPEN**.
- Op-amp macromodel validation on ±12 V: **OPEN**.
- Practical component selection / tolerance corners: **OPEN**.
- Position/axis response: separate workstream, not part of this on-axis fit.
- MIC 2: remains a second independent path on the same future microphone-simulation card, not a separate second mic card.

## 6. Source authority

The underlying microphone specifications and graph are from Shure SM57 User Guide v3.6 (2025-A), official guide:
https://pubs.shure.com/view/guide/SM57/en-US.pdf

The point table is approximate visual digitization of the published typical graph. All transfer-fit results in this note are project calculations based on that approximate table.
