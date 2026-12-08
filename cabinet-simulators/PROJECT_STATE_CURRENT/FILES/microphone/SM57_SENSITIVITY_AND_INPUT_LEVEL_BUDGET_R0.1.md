# SHURE SM57 — sensitivity and input-level budget R0.1

Date: 2026-12-07
Status: analytical calculation from Shure published sensitivity; not an acoustic SPL prediction for a particular cabinet.

## 1. Manufacturer reference

Shure SM57 User Guide v3.6 (2025-A):
- open-circuit sensitivity at 1 kHz: -56.0 dBV/Pa = 1.6 mV/Pa;
- actual output impedance: 310 ohm (rated impedance 150 ohm);
- 1 Pa corresponds to 94 dB SPL.

The frequency-response fit in `SM57_TRANSFER_FIT_AUDIT_AND_ANALOG_DERIVATION_R0.1.md` is normalized to 0 dB at 1 kHz. This note adds the absolute sensitivity reference; it does not change that relative response fit.

## 2. Open-circuit voltage versus acoustic pressure

Use p = 20 uPa * 10^(SPL/20), and Voc = 1.6 mV/Pa * p.

| SPL (dB re 20 uPa) | RMS pressure (Pa) | Open-circuit output (mV RMS) | Output (dBV) |
|---:|---:|---:|---:|
| 94 | 1.000 | 1.600 | -55.92 |
| 100 | 1.995 | 3.192 | -49.92 |
| 110 | 6.310 | 10.096 | -39.92 |
| 120 | 19.953 | 31.925 | -29.92 |
| 124 | 31.623 | 50.597 | -25.92 |
| 130 | 63.096 | 100.954 | -19.92 |
| 140 | 199.526 | 319.242 | -9.92 |

These are sine-equivalent RMS levels at 1 kHz using the nominal sensitivity. They are not predictions of SPL at a specific speaker, distance, cone location or amplifier setting. The cabinet acoustic transfer and placement must supply that pressure.

## 3. Approximate source-loading calculation

For a first-order Thevenin estimate, treat the 310 ohm actual output impedance as a series source resistance. The voltage ratio is Z_in / (310 ohm + Z_in).

| Input impedance | Voltage ratio | Level change |
|---:|---:|---:|
| 1 kOhm | 0.7634 | -2.35 dB |
| 2 kOhm | 0.8658 | -1.25 dB |
| 10 kOhm | 0.9700 | -0.26 dB |
| 100 kOhm | 0.9969 | -0.027 dB |
| 1 MOhm | 0.9997 | -0.0027 dB |

For the simulator's internal microphone-model output, use a high-impedance receiving stage (100 kOhm or higher as a design target) unless a deliberate mic-preamp loading characteristic is being modelled. This keeps the nominal 1 kHz sensitivity essentially unchanged. The table is a simple resistive estimate; cable capacitance and frequency-dependent capsule impedance are not represented.

## 4. Consequences for circuit headroom

At the 1 kHz sensitivity reference:
- 120 dB SPL corresponds to about 31.9 mV RMS open circuit;
- 130 dB SPL corresponds to about 101 mV RMS open circuit;
- 140 dB SPL corresponds to about 319 mV RMS open circuit.

The analogue filter must be checked at the maximum intended internal signal, not only with a 1 V AC small-signal source. For a first headroom sweep, use 32 mV RMS, 101 mV RMS and 319 mV RMS at 1 kHz, then repeat at the fitted response peak frequencies (5.360 kHz and 10.513 kHz). Do not interpret these as guaranteed SM57 maximum-SPL limits.

## 5. Boundaries and next validation

- This adds an absolute 1 kHz sensitivity anchor to the relative on-axis response model.
- It does not model diaphragm dynamics, magnetic circuit, coil inductance, transformer/capsule resonance, distortion, noise, proximity or off-axis response.
- The +6 to +10 dB proximity effect below 100 Hz at approximately 6 mm is a separate placement-dependent effect in Shure's guide; do not fold it into the fixed on-axis transfer fit.
- Next: use the actual selected active-filter topology and op-amp macromodel on +/-12 V; run AC, transient/headroom and component-corner simulations. Keep MIC 1 and MIC 2 as independent paths on the same future microphone card, with separate position/axis controls downstream.

## 6. Source

Shure, SM57 User Guide v3.6 (2025-A), official guide:
https://pubs.shure.com/view/guide/SM57/en-US.pdf
Specification values are manufacturer data. All SPL-to-voltage and resistive-loading values above are direct calculations from those data.
