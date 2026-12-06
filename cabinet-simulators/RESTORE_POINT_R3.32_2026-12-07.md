# RESTORE POINT R3.32 — Twin upper-band analytical closure

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Previous restore point: R3.31
Previous checkpoint commit: `799ccd92b55e4f1c4c4a74ac2346bc8ed948da8e`
Engineering continuation commit: `4a6aaa3cfa9365a7ff60823364337d2dfc723ace`

## What changed

Added `TWIN_UPPER_BAND_ANALYTICAL_CLOSURE_R0.1.md`.

- Resolved the PEQ gain-convention ambiguity: with A=10^(G/40), actual section-centre gain is G/2 dB. The old unreconciled gain table is superseded; do not double the current fitted parameters.
- Independently reran the rounded Twin MFB/summer/LP2 equations over 2,001 log points from 20 Hz to 20 kHz.
- Twin analytical realization: RMS error 0.11846 dB; maximum error 0.33327 dB at 5.291 kHz; absolute 1 kHz gain +0.00458 dB. PASS against the existing 0.15 dB RMS / 0.40 dB maximum limits.
- No circuit component values changed.

## Preserved baseline

- Twin R0.4 LF: CLOSED at equation/ideal-op-amp level; preserve values.
- Twin C12N driver array: prior SPICE PASS.
- Twin upper band: ideal-equation component realization PASS.
- Archived TLE2074 PARTS 4.03 full-network AC cross-check: prior limited 28-point PASS, max deviation 0.0220 dB. Not a verified TI model or large-signal sign-off.
- Twin full real-device / +/-12 V / headroom / stability / noise / tolerance / transient closure: OPEN.
- Bassman P10R driver array and upper-band analytical work preserved.
- Bassman physical LF target: OPEN; two rear aperture dimensions remain unknown. No Bassman LF component/BOM/PCB freeze.

## Next actions

1. Verify official TI TLE2074 model provenance and operating conditions, or select a currently procurable quad op amp with authenticated manufacturer model and +/-12 V compatibility.
2. Run full Twin network with authenticated model; close gain/phase, output swing, common-mode, load and stability.
3. Fix input/output signal contract, then validate transient crest factor and +4 dBu stress.
4. Close full tolerance/paired mismatch, noise/distortion and current/thermal budget.
5. Produce Twin schematic, priced Poland-available THT BOM and verified 60 x 90 mm PCB/DRC.
6. Only after Twin release gates, resume Bassman LF geometry and full-network synthesis.

No fabrication release is authorized by R3.32.
