# CAB-FENDER gain and headroom gate review R0.1

**Date:** 2026-12-06  
**Branch:** feature/cab-mic-rack-2u  
**Scope:** CAB-F1 Twin Reverb 2×12 C12N and CAB-F2 Tweed Bassman 5F6-A 4×10 P10R only.

## Purpose

Record the gain/headroom consequence of the current provisional HP1/HP2/LP4 Sallen-Key candidates before adding the broad low-mid and presence sections. This is an analytical design gate, not a released circuit or device validation.

## Existing candidate gain

From `CAB_FILTER_RC_CANDIDATES_R0.1.md`:

| Section | CAB-F1 Twin | CAB-F2 Bassman |
|---|---:|---:|
| HP2 passband gain | 2.231 | 2.266 |
| LP4 low-Q gain | 1.152 | 1.152 |
| LP4 high-Q gain | 2.235 | 2.235 |
| Product | 5.74 | 5.83 |
| Product, dB | +15.18 dB | +15.31 dB |

The rounded ngspice deck measured +14.935 dB and +15.067 dB at 1 kHz, respectively, under 100 Ω source / 100 kΩ load. The difference is consistent with the source loading and rounded values already recorded in `CAB_FILTER_RC_CANDIDATE_SPICE_RESULTS_R0.1.md`.

## +4 dBu provisional stress calculation

+4 dBu corresponds to 1.228 Vrms, or 1.737 Vpk for a sine wave.

The current candidate chain therefore implies, before the final normalization/attenuation stage:

| Quantity | CAB-F1 Twin | CAB-F2 Bassman |
|---|---:|---:|
| 1 kHz peak from +4 dBu input | 9.97 Vpk | 10.13 Vpk |
| Additional +12 dB presence peak factor | 3.981× | 3.981× |
| Peak at presence maximum, if cascaded at current gains | 39.7 Vpk | 40.3 Vpk |

These are ideal gain-budget calculations, not predictions of an actual op-amp circuit. They demonstrate that the current Sallen-Key gain allocation cannot be connected directly to a +4 dBu source. A post-filter output attenuator alone does not prevent internal clipping.

If the final transfer is normalized to 0 dB at 1 kHz, the required net output at the +12 dB presence maximum is still approximately 6.92 Vpk for a +4 dBu input. This output requirement must be compared with the selected device's guaranteed swing under each supply mode and the actual output load.

## Engineering decision

1. Do not extend the present Sallen-Key chain by simply appending the low-mid and presence stages.
2. Re-synthesize the complete loaded response with unity-passband or attenuating sections where practical (MFB / passive RC with buffering / distributed gain allocation), and reserve gain only where required by the normalized transfer target.
3. Treat the +12 dB presence fit as an unresolved upper-bound artifact until the source chart is digitized at higher resolution and the fit is repeated with widened bounds.
4. Keep the low-mid section broad and smooth; CAB-F2's Q=0.25 fit boundary is not a realizable narrow bell target and should be represented as a shelf-like contour.
5. Freeze no component values until the actual rack input maximum, output load and selected op-amp supply mode are specified and checked.
6. Re-run the complete loaded AC/phase and 1% R / 5% C corner analysis after the topology is revised.

## Status

- **PASS:** arithmetic conversion of +4 dBu and current ideal candidate gain products.
- **FAIL / NOT ACCEPTABLE:** direct use of the current Sallen-Key cascade at +4 dBu without gain redistribution; calculated ideal internal peak demand is far beyond practical op-amp swing.
- **OPEN:** actual input level contract, output load, final gain allocation, op-amp model, +12 V single-supply and ±12 V operation, complete contour synthesis, tolerance corners, phase/stability, noise/THD.
- **NOT RELEASED:** schematic, BOM, PCB and fabrication.

The two CAB branches remain electrically independent. No microphone, microphone position, axis or room response is included.
