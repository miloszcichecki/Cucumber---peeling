# CAB-FENDER upper-band parallel MFB synthesis R0.1

**Date:** 2026-12-06  
**Branch:** `cab-fender-twin-bassman`  
**Parent restore:** `RESTORE_POINT_R0.6_2026-12-06.md`  
**Status:** analytical ideal-network candidate; NOT an ngspice PASS and NOT a fabrication release.

## 1. Scope preserved

Exactly two independent paths:
- CAB-F1: Fender Twin Reverb 2×12, Jensen C12N, open-back LF dipole reference.
- CAB-F2: Tweed Bassman 5F6-A 4×10, Jensen P10R, provisional vented-box LF reference.

The R0.4 low-frequency networks remain unchanged. No Marshall, microphone, room, axis, position or other cabinet model is included. Both paths use the shared central ±12 V system architecture.

## 2. R0.6 upper-band normalization audit

The R0.6 reference points are normalized to 1 kHz. The earlier analytical PEQ transfer was being compared before applying the same 1 kHz normalization to the complete cascade. This caused a non-zero 1 kHz reference level to be mistaken for a normalized fit.

The corrected model now normalizes the product of all four PEQ sections and the final LP2 section by its own complex response at 1 kHz. The PEQ centre frequencies and Q values remain those in R0.6; the four section-gain parameters and final LP2 values were re-fitted against the seven source checkpoints.

Corrected normalized analytical fit:
| Parameter | Twin C12N | Bassman P10R |
|---|---:|---:|
| PEQ centres | 2 / 3 / 4 / 6 kHz | 1.5 / 3 / 4.2 / 5.5 kHz |
| PEQ Q | 1.5 / 3 / 2.5 / 3 | 1.5 / 2 / 3 / 3 |
| Re-fitted section parameters G | +5.937 / −4.945 / +8.239 / +3.809 | +5.393 / +7.579 / −6.689 / +3.812 |
| LP2 target fc | 7.135 kHz | 6.033 kHz |
| LP2 target Q | 0.6832 | 0.6733 |
| RMS error vs seven R0.6 upper-band points | 0.048 dB | 0.143 dB |
| Maximum absolute point error | 0.108 dB | 0.316 dB |

The seven source checkpoints remain provisional chart-derived values with approximately ±2 dB uncertainty. These fit errors are mathematical fit metrics, not physical cabinet accuracy.

The PEQ section convention is retained from R0.6:
`H_i(s)=(s^2+(A_i/Q_i)\omega_i s+\omega_i^2)/(s^2+(1/Q_i)\omega_i s+\omega_i^2)`, where `A_i=10^(G_i/40)`. The complete cascade is normalized at 1 kHz after multiplication by the final LP2 response.

## 3. Selected analogue topology

Each independent profile uses:
1. One buffered LF output feeding all four parallel MFB band-pass branches.
2. One unity-gain input inverter per profile, used by the dry/reference path and the negative-correction branch.
3. Four inverting MFB band-pass branches, one per PEQ centre.
4. One inverting summing amplifier with a dry/reference resistor and four independent branch resistors.
5. One Sallen-Key second-order LP2 section.

The MFB branches are parallel, not cascaded. The summer resistor ratios were optimized against the normalized R0.6 PEQ-cascade magnitude target. The MFB outputs are inverted: positive-boost branches are driven from the non-inverted buffered LF signal; negative-cut branches are driven from the unity-inverted signal. The dry/reference path is also driven from the inverted signal. The inverting summer therefore produces the required signed corrections while restoring the main-path polarity.

This topology follows the MFB band-pass equations in Texas Instruments, *Op Amps for Everyone*, Rev. B, §16.5.1.2, Fig. 16-34. The exact circuit topology and transfer equation are included in the companion SPICE deck; do not transfer the component labels to another MFB drawing without checking its node convention.

## 4. THT component candidates

All MFB capacitors are equal `C1=C2=10 nF` per branch. Resistors are E96 1% candidates. Capacitors are 5% film candidates. The values below are calculated/rounded candidates, not released BOM values.

### CAB-F1 — Twin C12N

| Branch | f0 target | Q target | R1 | R2 | R3 | C1=C2 | Summer Ri | Source polarity |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| T1 | 2.0 kHz | 1.5 | 11.8 kΩ | 23.7 kΩ | 3.40 kΩ | 10 nF | 24.3 kΩ | direct / boost |
| T2 | 3.0 kHz | 3.0 | 15.8 kΩ | 31.6 kΩ | 931 Ω | 10 nF | 34.0 kΩ | inverted / cut |
| T3 | 4.0 kHz | 2.5 | 9.76 kΩ | 20.0 kΩ | 866 Ω | 10 nF | 15.0 kΩ | direct / boost |
| T4 | 6.0 kHz | 3.0 | 7.87 kΩ | 15.8 kΩ | 464 Ω | 10 nF | 38.3 kΩ | direct / boost |

Twin LP2:
- `R1=R2=2.21 kΩ`, `C1=C2=10 nF`
- `Rg=10.0 kΩ`, `Rf=5.36 kΩ`
- Calculated `K=1.536`, `Q=0.6831`, `f0=7.202 kHz`
- Summer: `Rdry=10.0 kΩ`, `Rfb=5.982 kΩ` (5.90 kΩ + 82 Ω series)

### CAB-F2 — Bassman P10R

| Branch | f0 target | Q target | R1 | R2 | R3 | C1=C2 | Summer Ri | Source polarity |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| B1 | 1.5 kHz | 1.5 | 15.8 kΩ | 31.6 kΩ | 4.53 kΩ | 10 nF | 28.0 kΩ | direct / boost |
| B2 | 3.0 kHz | 2.0 | 10.7 kΩ | 21.0 kΩ | 1.50 kΩ | 10 nF | 16.9 kΩ | direct / boost |
| B3 | 4.2 kHz | 3.0 | 11.3 kΩ | 22.6 kΩ | 665 Ω | 10 nF | 23.2 kΩ | inverted / cut |
| B4 | 5.5 kHz | 3.0 | 8.66 kΩ | 17.4 kΩ | 511 Ω | 10 nF | 31.6 kΩ | direct / boost |

Bassman LP2:
- `R1=R2=2.61 kΩ`, `C1=C2=10 nF`
- `Rg=10.0 kΩ`, `Rf=5.11 kΩ`
- Calculated `K=1.511`, `Q=0.6716`, `f0=6.098 kHz`
- Summer: `Rdry=10.0 kΩ`, `Rfb=5.62 kΩ`

Input inverter per profile: `Rin=10.0 kΩ`, `Rf=10.0 kΩ`.  
A separate low-impedance splitter buffer is required after the Twin R0.4 output because four MFB input branches plus the inverter would otherwise load the existing Twin output divider. The Bassman R0.4 path already ends in a buffer.

## 5. Rounded-component analytical validation

The companion checker evaluates 2,001 logarithmically spaced points from 20 Hz to 20 kHz using the exact ideal transfer equations of the MFB topology, summer and Sallen-Key LP2 network. The target is the corrected normalized PEQ-cascade model described above.

| Metric | Twin C12N | Bassman P10R |
|---|---:|---:|
| RMS circuit-realization error | 0.118 dB | 0.184 dB |
| Maximum absolute circuit-realization error | 0.333 dB | 0.618 dB |
| Frequency of maximum error | 5.29 kHz | 3.80 kHz |
| Absolute 1 kHz gain with rounded summer feedback | +0.005 dB | +0.023 dB |

At the seven R0.6 source checkpoints, the rounded ideal network gives:
- Twin: +1.302, +2.278, −0.023, +3.369, +0.370, −3.766, −7.073 dB.
- Bassman: +1.513, +0.980, +2.141, −2.207, −2.740, −7.201, −10.566 dB.

These are ideal-equation results only. The Bassman 4 kHz point is the largest visible checkpoint mismatch; the source graph uncertainty is still larger, but this mismatch remains recorded rather than hidden.

## 6. Op-amp channel budget

| Path | Existing LF channels | Added splitter / inverter / MFB / summer / LP2 | Total |
|---|---:|---:|---:|
| Twin | 2 | 8 | 10 |
| Bassman | 3 | 7 | 10 |
| CAB-FENDER total | 5 | 15 | 20 |

The added Twin channels are: splitter buffer, input inverter, four MFB band-pass stages, summer and LP2.  
The added Bassman channels are: input inverter, four MFB band-pass stages, summer and LP2; its R0.4 output buffer is already counted in the existing LF channels.

A 5×quad-op-amp allocation is the present channel-count estimate. Package choice is NOT selected. The shared ±12 V rail operation, exact op-amp common-mode/output swing, GBW, noise, distortion, stability, supply current and thermals remain unvalidated. Board area and THT placement feasibility are also OPEN.

## 7. Validation status and next gates

- **PASS — analytical:** normalized PEQ re-fit to the seven R0.6 points.
- **PASS — analytical:** rounded ideal MFB/summer/LP2 component network checked at 2,001 points.
- **NOT RUN:** ngspice execution of the companion circuit deck.
- **NOT RUN:** real op-amp macromodel / ±12 V rail checks.
- **NOT RUN:** 1% R / 5% C full-cascade corners, phase, noise, distortion, transient and cross-branch coupling.
- **OPEN:** final source/load contract and maximum signal level.
- **OPEN:** Bassman enclosure volume, port/end correction, port velocity and excursion.
- **OPEN:** full schematic, complete BOM, PCB layout, DRC, prototype and measurement.

The previous R0.4 low-frequency deck is preserved and must not be overwritten. No production BOM, PCB or fabrication release is authorized by this synthesis.

## 8. References

- Texas Instruments, *Op Amps for Everyone*, Rev. B, §16.5.1.2, Fig. 16-34, MFB band-pass topology and design equations: https://web.mit.edu/6.101/www/reference/op_amps_everyone.pdf#page=315
- Existing project basis: `RESTORE_POINT_R0.6_2026-12-06.md`, `FULL_BAND_TARGET_RECONCILIATION_R0.1.md`, `CAB_FENDER_LOW_FREQUENCY_FILTERS_R0.4.cir`.


## 9. Conditional signal-level stress estimate

The previous project gate used +4 dBu as a provisional stress case. It is not yet a binding rack input specification. For reference, +4 dBu = 1.228 Vrms = 1.737 Vpk.

Using the rounded ideal upper-band network, normalized at 1 kHz:
- Twin maximum final-output magnitude is approximately 1.475 V/V, giving about **2.56 Vpk** at +4 dBu.
- Bassman maximum final-output magnitude is approximately 1.285 V/V, giving about **2.23 Vpk** at +4 dBu.
- The maximum MFB branch output is approximately 1.78 Vpk for Twin and 1.75 Vpk for Bassman.
- The maximum summing-amplifier output before LP2 is approximately 1.78 Vpk for Twin and 1.56 Vpk for Bassman.

These figures are conditional ideal-equation estimates, not real-op-amp headroom results. They assume the LF path delivers approximately the 1 kHz reference level to the upper-band network. They exclude actual source impedance, the exact LF-stage loaded gain, transient crest factor, op-amp output swing under load, common-mode range, clipping recovery and supply interaction. The +4 dBu contract must be confirmed before any device or output-level release.
