# SM57 op-amp candidate evaluation — TLE2074AIN vs OPA1654

Date: 2026-12-07  
Project restore context: user-designated R3.52; repository branch: `cab-fender-twin-bassman`  
Status: **engineering screening only — no op-amp is frozen for production**

## Why TLE2074AIN is being evaluated

The user requested that the SM57 active-filter design be tested with the same quad op-amp used on the CAB-FENDER speaker card: **TLE2074AIN, PDIP-14**. This is the preferred first candidate for continuity with the speaker-card design. It must not be assumed to pass merely because it was selected for the speaker card.

The earlier speaker-card work had a pin-assignment/footprint mapping problem. Any TLE2074AIN implementation must use the manufacturer's PDIP-14 pinout and be independently checked against the symbol, footprint, and generated netlist before PCB release.

## Relevant device facts

### TLE2074AI / TLE2074AIN

TI identifies TLE2074A as an active quad JFET-input amplifier. Published headline values include 10 MHz typical GBW, 40 V/µs typical slew rate, 38 V maximum total supply, 1.625 mA typical quiescent current per channel, and 12 nV/√Hz typical input voltage noise at 1 kHz. The current TI datasheet gives 32 V/µs under its specified electrical-characteristic test conditions; use the test-condition-specific value rather than treating headline and guaranteed/tested values as interchangeable.

At ±12 V, the 24 V total supply is inside the published 4.5 V to 38 V operating supply range. The device is not rail-to-rail at its output. Check actual common-mode and output headroom at the intended signal bias and load.

### OPA1654 comparison reference

OPA1654 is retained as a low-noise comparison candidate, not as a pre-approved replacement. TI publishes 4.5 nV/√Hz at 1 kHz, 18 MHz GBW, 10 V/µs slew rate, 2 mA/channel typical supply current, rail-to-rail output, and ±2.25 V to ±18 V supply operation. It is also a quad FET-input device.

## First-order input-noise screen

For the existing SM57 electrical source model, use the documented 310 Ω Thevenin source resistance. At 300 K its thermal-noise density is approximately 2.27 nV/√Hz.

Using only the published 1 kHz voltage-noise densities and treating the source and amplifier voltage noise as uncorrelated:

- TLE2074AI: sqrt(12² + 2.27²) = approximately **12.21 nV/√Hz**.
- OPA1654: sqrt(4.5² + 2.27²) = approximately **5.04 nV/√Hz**.
- OPA1654 is approximately **7.69 dB lower** in this simplified 1 kHz input-referred voltage-noise comparison.

This is a screening calculation only. It excludes current-noise interaction with the source impedance, 1/f noise, resistor-network noise, gain distribution, filter noise gain, output loading, power-supply coupling, and actual frequency weighting. It is not a full EIN or microphone SNR result.

## Required A/B simulation before selection

Build two electrically identical SM57 active-filter variants, changing only the op-amp model:

1. TLE2074AIN / TLE2074AI model, with the exact quad-channel pin mapping.
2. OPA1654 model as a low-noise comparison.

Use the actual ±12 V rails and the existing 310 Ω source / 100 kΩ receiving-load boundary. Keep the existing fitted target transfer function and its 40 Hz–15 kHz comparison points unchanged.

For each candidate, run and archive:

- DC operating point, input common-mode range, output bias and rail headroom.
- AC magnitude and phase from 10 Hz to at least 100 kHz; compare against the existing target fit.
- Transient at low level and at the maximum source-level case already defined by the project; report clipping and slew behaviour.
- Input-referred noise, including 310 Ω source noise, all filter resistors, op-amp voltage noise and current noise.
- Stability with the actual feedback and capacitive load, including phase margin or a documented loop-gain method.
- ±5% passive corners and supply corners; verify no stage saturates at the worst-case boost.

A generic ideal op-amp or a hand-made single-pole macro-model may be used for topology debugging only. It must not be presented as validation of either silicon device. Use vendor macromodels where available and record model provenance and limitations.

## Provisional engineering decision

- **TLE2074AIN is the requested first A/B candidate** and is compatible with the intended ±12 V total supply range.
- **It is not yet selected for the SM57 production design.** Its 1 kHz voltage-noise density is materially higher than OPA1654, which matters in a microphone-level signal path.
- OPA1654 remains the noise-performance comparator. The decision must follow complete noise, headroom, AC, transient, and stability results.
- Do not change the already passing SM57 Thevenin-source regression or its digitized on-axis fit data as part of this op-amp evaluation.

## Source references

- TI TLE2074A product page and datasheet: https://www.ti.com/product/TLE2074A
- TI TLE207x/TLE207xA datasheet (SLOS181): https://www.ti.com/lit/ds/symlink/tle2074a.pdf
- TI OPA1654 product page and datasheet: https://www.ti.com/product/OPA1654
- TI OPA165x datasheet (SBOS477B): https://www.ti.com/lit/ds/symlink/opa1654.pdf

## Related project baseline

The R3.50 checkpoint records the SM57 source-level and independent transfer-fit regressions as PASS, while explicitly leaving the physical active-filter circuit, op-amp model, ±12 V AC/transient/headroom/noise/stability, and component-corner validation OPEN. It also records that the CAB-FENDER daughtercard and MAINBOARD are placement-only, with no copper routing or vias. Preserve that release boundary.
