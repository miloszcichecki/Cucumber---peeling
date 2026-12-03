# AB763 NFB transient vs AC return-ratio sign erratum — R1.41

**Date:** 2026-12-03  
**Scope:** reconcile the output-stage closed-loop transient with the prior Middlebrook AC return-ratio interpretation.  
**Status:** transient evidence identifies the stable candidate polarity; AC return-ratio phase/gain extraction remains unvalidated.

## 1. Reproducible transient evidence

Run 2 of `ngspice-transient-diagnostic.yml` (`47008178292`) executed four 500 µs decks with ngspice 45.2:

| Case | Output RMS, 100–500 µs | Min | Max |
|---|---:|---:|---:|
| Closed NFB, prior R0.5 polarity (Khot negative, Kcold positive) | 130.416 V | −1317.404 V | +906.830 V |
| NFB opened at the secondary injection plane | 0.327451 V | +0.016743 V | +0.421109 V |
| Secondary coupling signs reversed (Khot positive, Kcold negative) | 0.179938 V | −0.244884 V | +0.209675 V |
| Closed NFB, output grid stoppers increased to 10 kΩ | 128.544 V | −1266.970 V | +882.381 V |

The closed loop with the former polarity has a nonphysical runaway. Opening the feedback path removes it. Reversing the secondary phase removes the runaway and gives lower output level than the open-loop case, consistent with negative feedback. Changing grid-stopper resistance does not remove the failure.

## 2. Full integrated confirmation

The R0.6 candidate full decks use the reversed secondary coupling signs while preserving the original R0.5 circuit values and topology otherwise. Both Normal and Vibrato 1.2 s full-path smoke decks completed with ngspice 45.2, 122,836–123,007 transient rows, and no timestep or parser error.

At 1.0–1.05 s:
- Normal output RMS: 0.158659 V;
- Vibrato output RMS: 1.24356 V;
- A/B/C/D rails: approximately 461.5/460.8/448.8/410.1 V (Normal);
- bias grid average: approximately −52.07 V;
- heater RMS: 6.289 V.

The complete 3.0 s NORMAL/VIBRATO run is the next acceptance gate. The 1.2 s smoke run is not the final full validation.

## 3. What remains valid and what is withdrawn

Still valid as independent measurements:
- Hammond 1750W replacement-proxy open-circuit primary inductance, ratio and short-circuit leakage;
- measured NFB injection-plane impedance ratio `|Z2/Z1|`, subject to its frequency range.

Withdrawn pending correction:
- the prior R0.6/R0.8 AC return-ratio phase margins and gain margins;
- the classification of the former R0.5 dot assignment as the stable/factory polarity;
- the classification of reversed-secondary signs as a wrong-polarity control.

The AC data and transient result are inconsistent. The Middlebrook voltage-injection formula, the source polarity, the definitions of `Vx`/`Vy`, and the impedance correction must be re-derived and validated against a known closed-loop stable/unstable control before any AC margin can be accepted.

## 4. Factory evidence boundary

The C-FD schematic/layout show the NFB connection from the speaker-secondary network into the V6 PI tail/grid network, but do not mark TR3 winding polarity dots. The stable R0.6 phase is therefore a functional inference from time-domain negative-feedback behaviour, not a direct factory dot observation. The V7/V8 and V9/V10 pair memberships remain cross-source corroborated; their absolute winding phase is not established by the factory drawings.

## 5. Restore points

- Pre-diagnostic restore: `restore/AB763-main-before-oscillation-debug-20261203`
- R0.6 candidate after 1.2 s smoke: `restore/AB763-R0.6-full-smoke-passed-20261203`

Do not overwrite R0.5 or the earlier R0.4/R0.5 restore points.
