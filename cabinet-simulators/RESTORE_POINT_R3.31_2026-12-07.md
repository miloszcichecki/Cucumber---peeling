# RESTORE POINT R3.31 — Twin target closure / Bassman open-back LF rebuild

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Previous restore point: R3.30 (`dbe2e1bc413b346d09253e70bb910aef2e818b2f`)
Previous engineering commit: `c36f1eaef5698457e7b61d51463d1c87686f19aa`

## Corrections to R3.30

R3.30 described the Twin low-frequency target-vector discrepancy as still open. That statement did not incorporate the existing `LF_TARGET_RECONCILIATION_R0.3.md` and `LOW_FREQUENCY_MODEL_RECONCILIATION_R0.2.md` already present in this branch.

The authoritative Twin target is the product of:
- first-order dipole HP, fc=109.18 Hz;
- C12N free-air second-order HP, f0=113 Hz, Q=1.02;
- normalization to the channel's own 1 kHz magnitude.

The R0.4 component network has already been independently evaluated over 2,001 logarithmic points from 20 Hz to 1 kHz, with maximum absolute error 0.187 dB at 58.3 Hz. The R3.30 recomputation independently confirms the component values:
- HP1: 31.0 kΩ / 47 nF, fc=109.23 Hz;
- buffered Sallen-Key HP2: 63.4 kΩ / 63.4 kΩ, 22 nF / 22 nF, K=2.02, fc=114.11 Hz, Q≈1.0204;
- loaded output divider: 9.09 kΩ series, 10 kΩ shunt, 100 kΩ load.

**Twin LF equation/target reconciliation is CLOSED.** Do not retune this block to the superseded acoustic table. Preserve its component values and completed driver-array/tolerance work.

## Bassman correction

The R3.29 evidence update identifies a two-part-open rear on a specialist 5F6-A reproduction cabinet. It supersedes the earlier assumption that the physical 5F6-A reference is a sealed or vented enclosure.

Added `BASSMAN_OPEN_BACK_LF_PARAMETER_SWEEP_R0.1.md`:
- removes the old 75.4 L / 80 Hz Small vented response from the physical Bassman target;
- calculates a first-order dipole-envelope sensitivity screen for L_eff=0.229–0.597 m;
- shows a 7.47 dB spread at 40 Hz and 5.41 dB at 100 Hz across that deliberately broad geometry bracket;
- explicitly leaves the physical LF target and component values OPEN because the two rear aperture dimensions are not documented.

Do not use the old Bassman MFB vented-box LF block for a physical 5F6-A release. Preserve the P10R electrical driver model and prior upper-band candidate/tolerance work without treating them as proof of the complete cabinet response.

## Locked architecture / constraints

- Exactly two independent cabinet-only profiles: Twin 2×12 Jensen C12N; Bassman 4×10 Jensen P10R.
- One 60×90 mm THT-preferred card, shared ±12 V / 0 V rails; SOIC op amps only on preassembled THT adapters.
- No microphone, room, ambience, reverb, axis/placement simulation, or other cabinet families.
- Twin speaker array: two 8 Ω drivers in parallel = 4 Ω nominal.
- Bassman speaker array: four 8 Ω drivers in parallel = 2 Ω nominal. This is a speaker-reference impedance only; the low-level line output load is specified separately.
- Level-match the two paths within 0.5 dB at the declared reference frequency.
- No final hardware/BOM/PCB release until real-device, rail/headroom, stability, load, transient, noise, tolerance and physical-target gates pass.

## Remaining work — priority order

1. **Twin first:** integrate preserved upper-band parallel MFB/summer/LP2 network with the closed LF block; resolve the PEQ gain-convention audit; validate full 20 Hz–20 kHz with an authenticated real op-amp model on ±12 V.
2. Run headroom/common-mode/output swing, stability/phase margin, output-load, transient, noise/distortion, full tolerance corners and paired mismatch checks; close 1 kHz channel matching.
3. Produce the final Twin schematic, priced Poland-available THT BOM and verified 60×90 mm PCB/DRC.
4. **Bassman second:** obtain dimensioned rear-panel aperture geometry for the selected 5F6-A reference (or explicitly define a reproducible reference geometry); then build the open-back LF target and replace only the invalid vented LF block. Integrate the preserved upper-band path and run the same real-device and full-system validation.
5. Produce Bassman schematic/BOM/PCB only after its physical LF target is frozen and validated.

## Status at R3.31

- Twin driver array: prior SPICE PASS preserved.
- Twin LF target/equation and component calculation: CLOSED / analytical pass (not real-op-amp hardware pass).
- Twin upper band: candidate topology and tolerance work preserved; real-device full-band validation OPEN.
- Bassman driver array: prior SPICE PASS preserved.
- Bassman upper band: analytical candidate/tolerance work preserved; not a full-cabinet pass.
- Bassman physical LF target: OPEN / NOT FROZEN.
- Final fabrication package for either channel: NOT RELEASED.
