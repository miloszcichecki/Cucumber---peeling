# Op-amp noise and quad-package trade-off R0.1
Date: 2026-12-06
Scope: current first card only, Twin Reverb 2x12 + Bassman 4x10.

## Candidate status
Leading DIP quad candidate: TI TLE2074IN (PDIP-14, four channels).
TI product page lists 10 MHz GBW, 40 V/us slew rate, 12 nV/√Hz typical input voltage noise, 1.625 mA/channel typical quiescent current, 4.5–38 V total supply range and an official PSpice model SLOJ114.ZIP.
The TI model download endpoint was not accessible from the current retrieval environment. The model has NOT been downloaded or simulated.
The historical TLE2074 datasheet includes a Boyle single-amplifier macromodel declaration: .SUBCKT TLE2074 1 2 3 4 5. This is a five-terminal single-channel model, not a four-channel package model. Do not treat its five terminals as the physical PDIP-14 pinout. Current SLOJ114 must be inspected and its external order verified before use.
The current TI product page and datasheet confirm PDIP-14 package availability; TI lists TLE2074IN as active. Distributor inventory/lead time varies.

## Simplified voltage-noise comparison
At 300 K, a resistor has thermal-noise density sqrt(4*k*T*R).
Approximate source-resistor thermal noise:
- 1 kΩ: 4.07 nV/√Hz
- 10 kΩ: 12.87 nV/√Hz
- 100 kΩ: 40.7 nV/√Hz

Combine only this source-resistor voltage noise and the op-amp's typical voltage-noise density by root-sum-square:
e_total = sqrt(e_R^2 + e_n_opamp^2).

| Source resistance | OPA2134 8 nV | TLE2074 12 nV | TL074 37 nV |
|---:|---:|---:|---:|
| 1 kΩ | 8.98 nV/√Hz | 12.67 nV/√Hz | 37.22 nV/√Hz |
| 10 kΩ | 15.15 nV/√Hz | 18.18 nV/√Hz | 39.17 nV/√Hz |
| 100 kΩ | 41.48 nV/√Hz | 42.43 nV/√Hz | 55.00 nV/√Hz |

This is an illustrative one-resistor/one-amplifier comparison only. It excludes feedback-network resistor noise, current noise, noise gain, frequency shaping, integration bandwidth and summation of noise from multiple stages. It is not a prediction of final output noise or SNR. It shows why the 12 nV/√Hz TLE2074 candidate remains plausible against 8 nV/√Hz OPA2134 in higher-resistance nodes, while TL074's 37 nV/√Hz is a much weaker audio choice.

## Package-count and independence options
The current ideal deck audit still requires 20 independent amplifier channels:
- minimum arithmetic with quad DIP: 5 packages.
- 6 packages if the Twin and Bassman channels are allocated to separate package groups (3 each).
- 5-package layout places 2 Twin channels and 2 Bassman channels inside one shared quad package. No signal nodes are shared; only package silicon and supply pins are common.
Audio priority rule: use 5 only if a crosstalk / common-rail coupling test shows no measurable degradation against the 6-package separated baseline. If it does, retain 6. Do not delete any active stage to reach 5.

## Slew-rate calculation
For a sinusoid, SR = 2*pi*f*Vpk.
At provisional 2.56 Vpk:
- 10 kHz: 0.16085 V/us; TLE2074 typical margin 248.7:1.
- 20 kHz: 0.32170 V/us; margin 124.3:1.
This is only the mathematical sine-wave slew requirement. It does not prove THD, stability, overload recovery or high-Q filter behavior.

## Power estimate
TI lists 1.625 mA/channel typical:
- 20 channels × 1.625 mA = 32.5 mA total quiescent current.
- At ±12 V, 24 V × 32.5 mA = 0.780 W total quiescent IC dissipation estimate.
Recalculate with the actual model and package thermal limits before PCB release.

## Next gates
1. Retrieve TI's current SLOJ114.ZIP; verify its checksum, contents, .SUBCKT, pin order, dependencies and noise behavior.
2. Run one-channel model OP/AC/transient in ngspice 47.
3. Build a four-channel package wrapper only from verified channel pin mapping; check whether the TI model is one channel or multi-channel.
4. Replace ideal E sources progressively in Twin and Bassman.
5. Compare 5-package mixed vs 6-package separated allocations using common supply impedance and channel-coupling tests.
6. Noise/THD, headroom, phase margin, overload, tolerance corners and thermal gates must pass before final BOM.

## Sources
- TI TLE2074 product page: https://www.ti.com/product/TLE2074
- TI TLE2074 datasheet: https://www.ti.com/lit/ds/symlink/tle2074.pdf
- TI TLE2074/TLE2074A PSpice model listing: SLOJ114.ZIP, linked from the product page.
- TI OPA2134 product page: https://www.ti.com/product/OPA2134
- TI TL074 product page: https://www.ti.com/product/TL074
