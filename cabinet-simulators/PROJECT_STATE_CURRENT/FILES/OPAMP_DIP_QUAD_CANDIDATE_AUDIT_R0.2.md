# Quad DIP op-amp candidate audit R0.2
Date: 2026-12-06
Branch: cab-fender-twin-bassman
Scope: first card only — Twin Reverb 2x12 + Bassman 4x10.
Supersedes candidate preference in R2.0 where TL074CP was listed as the quad alternative.

## Decision criteria
1. Keep all active stages required by the audio response; do not delete a channel merely to lower IC count.
2. Prefer four-channel PDIP-14 parts to reduce package count and user assembly effort.
3. Require ±12 V operation, low audio noise/distortion, enough GBW and slew-rate margin, active/obtainable ordering code, and an authentic vendor SPICE model.
4. Final selection only after model-level ngspice validation of the complete Twin and Bassman circuits.

## Quad candidates

| Part | Package | Channels | GBW typ. | Slew typ. | Noise typ. | Supply | Model / lifecycle |
|---|---|---:|---:|---:|---:|---|---|
| TI TLE2074IN | PDIP-14 | 4 | 10 MHz | 40 V/us | 12 nV/√Hz (TI product details) | ±2.25 to ±19 V | TI PSpice SLOJ114.ZIP listed; ACTIVE; PDIP |
| TI TL074CP | PDIP-14 | 4 | 3 MHz | 13 V/us | 37 nV/√Hz | ±3.5 to ±15 V (total 7–30 V) | TI product page; active |
| ST MC33079N | DIP-14 | 4 | 15 MHz | 7 V/us | 4.5 nV/√Hz | ±2.5 to ±15 V | DIP ordering code is marked obsolete by distributor; current ST active order codes are SO-14 only; Rev.5 datasheet removed macromodel |
| TI OPA4134 | SOIC-14 | 4 | 8 MHz | 20 V/us | 8 nV/√Hz | ±2.5 to ±18 V | Not a through-hole package; reject for user's assembly requirement |

## Leading candidate: TI TLE2074IN
Why it leads:
- Four channels in one ordinary PDIP-14 package; fits a socket and is hand-solderable.
- 10 MHz GBW and 40 V/us slew rate provide substantially more nominal bandwidth/slew margin than TL074.
- TI lists 12 nV/√Hz typical noise in product details; family marketing text also mentions a 17 nV/√Hz maximum noise floor, so use the detailed datasheet conditions and verify model/noise analysis rather than treating a single headline value as a guaranteed full-circuit noise result.
- TI lists TLE2074/TLE2074A PSpice model SLOJ114.ZIP.
- TLE2074IN is the industrial PDIP-14 order code; product listing marks it ACTIVE. Distributor stock can vary; recheck procurement before BOM release.

## Package-count arithmetic for the current card
Existing ideal deck audit: 10 amplifier channels Twin + 10 Bassman = 20 channels.
- Dual OPA2134PA: 20/2 = 10 packages.
- Quad TLE2074IN: 20/4 = 5 packages if the four independent channels in each package may be allocated across the two modules.
- Conservative physical partition: 3 quad packages for Twin + 3 for Bassman = 6 packages, leaving 2 unused channels in each module's allocation. This keeps all four modules' channels for one cabinet profile within dedicated packages.
- Target cost-minimum arrangement: 5 packages, comprising 2 fully Twin-assigned packages, 2 fully Bassman-assigned packages, and one package containing 2 channels from Twin plus 2 from Bassman. This is only acceptable if package-level crosstalk, supply coupling and real-model simulations pass. The signal paths remain electrically separate; they share only the silicon package and supply pins.
- Do not claim 5 packages as final BOM until crosstalk/supply interaction is tested. If that test degrades audio, use 6.

## Preliminary slew-rate calculation
For a sine wave, SR_required = 2*pi*f*Vpk.
Using a provisional stress level of 2.56 Vpk:
- 10 kHz: 0.16085 V/us.
- 20 kHz: 0.32170 V/us.
TLE2074 nominal 40 V/us gives ratios 248.7:1 and 124.3:1. This is a comfortable theoretical slew margin, but it does not prove THD, stability, phase margin or overload recovery in the high-Q MFB networks. The 2.56 Vpk level remains provisional until an input-level contract is established.

## Power estimate
TI product details list typical quiescent current 1.625 mA per channel:
- 20 channels: 32.5 mA total quiescent current.
- At ±12 V rails, approximate quiescent IC dissipation is 24 V × 32.5 mA = 0.780 W total, or ~156 mW per quad package average for five packages, before signal/load-related dissipation.
- This is a first-order estimate; final thermal calculation must use the exact package limits, rail tolerance and real operating points.

## Explicit non-selection / caveats
- TL074CP: mechanically convenient and inexpensive but its 37 nV/√Hz noise and 3 MHz GBW make it inferior to TLE2074 for this audio-filter board; retain only as fallback.
- MC33079N: electrically attractive audio quad, but DIP order code is listed obsolete; ST's current active product options surfaced are SO-14, which user cannot solder. Do not design around it.
- OPA2134PA remains the dual-channel lower-noise alternative (8 nV/√Hz) if TLE2074 noise/distortion validation fails, at the cost of 10 packages.
- Do not use any SMD package without explicit user consent.

## Open verification gates
1. Download authentic TI SLOJ114.ZIP and inspect the .SUBCKT declaration, pin order, model dependencies and license/readme.
2. Run the authentic model in the user's ngspice 47 environment; test OP, AC, transient, output swing, overload recovery and capacitive-load stability.
3. Replace ideal VCVS channels stage-by-stage in both cabinets; keep untouched ideal baseline decks.
4. Simulate 5-package mixed assignment vs 6-package separated assignment, including channel-to-channel feedthrough and common-rail impedance.
5. Compare complete-circuit noise/THD, frequency response, phase margin, clipping/headroom and component tolerance corners.
6. Only then freeze the IC count and BOM.

## Sources
- TI TLE2074 product page: https://www.ti.com/product/TLE2074
- TI TLE2074 PSpice model listing: SLOJ114.ZIP, linked from product page.
- TI TLE2084 family datasheet (secondary quad PDIP candidate, but model not yet confirmed): https://www.ti.com/lit/ds/symlink/tle2084.pdf
- ST MC33079 datasheet: https://www.st.com/resource/en/datasheet/mc33079.pdf
- DigiKey MC33079N lifecycle / DIP listing: https://www.digikey.com/en/products/detail/stmicroelectronics/MC33079N/599540
- Channel count: OPAMP_CHANNEL_AUDIT_R0.1.md
