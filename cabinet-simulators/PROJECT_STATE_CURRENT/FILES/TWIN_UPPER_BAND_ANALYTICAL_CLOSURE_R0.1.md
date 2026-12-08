# TWIN upper-band analytical closure R0.1

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Starting checkpoint: R3.31 (branch head `799ccd92b55e4f1c4c4a74ac2346bc8ed948da8e`)

## Scope

Continue the R3.31 priority order: Twin first. Preserve the closed Twin low-frequency block, driver-array model, passive tolerance evidence and the existing upper-band candidate. No Bassman LF retuning is authorized.

## PEQ gain-convention resolution

The PEQ section is:

`H_i(s)=(s^2+(A_i/Q_i)w_i s+w_i^2)/(s^2+(1/Q_i)w_i s+w_i^2)`

with `A_i=10^(G_i/40)`.

At the section centre frequency, the magnitude is `A_i`, so its centre-frequency gain is `20 log10(A_i)=G_i/2 dB`. Therefore `G_i` is a fit parameter in the published parameterization, not the actual centre gain in dB. The older gain table cannot be interpreted as actual centre gains without refitting. Do not simply double the parameters.

The current R0.1 synthesis already refits the four section parameters against the seven upper-band target points using the complete-cascade 1 kHz normalization. Keep those fitted values; the old unreconciled table is superseded.

## Independent calculation rerun

Re-evaluated the exact equations and rounded component values from `validate_peq_parallel_r01.py` over 2,001 logarithmically spaced points from 20 Hz to 20 kHz.

| Metric | Twin C12N |
|---|---:|
| RMS error vs normalized PEQ target | 0.11846 dB |
| Maximum absolute error | 0.33327 dB |
| Frequency of maximum error | 5.291 kHz |
| Absolute 1 kHz gain | +0.00458 dB |

Result: **PASS — ideal-equation component realization**, within the existing Twin limits (RMS <= 0.15 dB; maximum <= 0.40 dB).

The exact component baseline remains the values in `CAB_FENDER_PEQ_PARALLEL_SYNTHESIS_R0.1.md` and `CAB_FENDER_PEQ_PARALLEL_AC_TEST_R0.3.cir`. No component values changed.

## Preserved independent device-model evidence

`TLE2074_ARCHIVAL_PARTS403_CROSSCHECK_R0.1.md` records a successful 28-point full-network AC comparison using the archived PARTS 4.03 single-channel TLE2074 model through the pin-compatible wrapper:
- maximum deviation from ideal VCVS reference across Twin and Bassman: 0.0220 dB;
- Twin worst deviation: -0.0089 dB at 8 kHz.

This is preserved evidence, not a new run in this continuation. The archival model is not checksum-verified against TI SLOJ114, was authored for +/-15 V conditions, and is not trustworthy for clipping/headroom, slew, distortion, noise, output-current limit or overload recovery. The prior 10.5 Vpk transient result is explicitly not accepted as real-device headroom proof.

## Twin status after this gate

- Driver array: prior SPICE PASS preserved.
- LF target and R0.4 component network: equation closure complete; ideal-op-amp validation preserved.
- Upper-band MFB/summer/LP2: ideal-equation realization PASS.
- Archival TLE2074 AC cross-check: prior limited PASS preserved.
- Full 20 Hz-20 kHz real-device validation: OPEN.
- Device provenance, +/-12 V output swing/common-mode, loaded stability/phase margin, noise/distortion, slew/transient recovery, tolerance and paired mismatch: OPEN.
- Final schematic, Polish-priced BOM, 60 x 90 mm PCB/DRC and hardware test: NOT RELEASED.

## Next mandatory Twin gates

1. Verify the official TI TLE2074 model/source and operating conditions, or select a currently procurable quad op amp with a trustworthy manufacturer model and compatible +/-12 V operation.
2. Run the complete Twin path with that authenticated model; measure full-band gain/phase, output swing, common-mode, load and stability.
3. Validate transient crest-factor and +4 dBu stress only after the actual input/output contract is fixed.
4. Run full tolerance corners and paired mismatch on the complete Twin cascade, then close noise/distortion and thermal/current budget.
5. Produce the Twin-only schematic, priced Poland-available THT BOM and verified 60 x 90 mm PCB/DRC.

## Bassman hold point

Keep the P10R driver-array and upper-band analytical work. The old 75.4 L / 80 Hz vented response is not a physical 5F6-A target. The two rear apertures of the selected partially-open reference cabinet remain undocumented. Do not freeze Bassman LF components, BOM or PCB until a dimensioned aperture geometry or an explicitly declared reproducible reference geometry is available.
