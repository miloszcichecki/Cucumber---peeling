# RESTORE POINT R3.33 — Twin device candidate / official model gate

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Previous restore point: R3.32
Previous checkpoint commit: `caffecad175680b6ef1e61451fe6e859ed8fdf21`
Engineering commits after R3.32:
- `651e9f17b85bc6c9d6b8b5d6c6e83dd0b53d8863` — add CI workflow to fetch and inspect TI SLOJ114.
- `12bf9dd95ebc5f5530fb820b32ef10317979a239` — record TLE2074AIN procurement/device candidate.

## New device candidate

Preferred candidate for the next validation gate: TI TLE2074AIN, quad JFET op amp, PDIP-14, THT, industrial temperature grade. TI lists the family ACTIVE / Production, with 10 MHz typical GBW, 40 V/µs typical slew rate and 4.5–38 V total supply range. The proposed ±12 V rails are within the allowed supply range.

DigiKey Poland snapshot: 334 units shown, 17.57 PLN excluding VAT / 21.61 PLN including VAT each. Five packages for the current 20-channel two-profile estimate: 87.85 PLN net / 108.06 PLN gross before shipping. This is a candidate procurement snapshot only; stock and price must be rechecked at order time.

TI product page lists official SLOJ114.ZIP PSpice model for TLE2074/TLE2074A. A new workflow was added to retrieve and inspect it. Download, model syntax inspection and ngspice execution are NOT yet confirmed.

## Preserved circuit state

- Twin R0.4 low-frequency target and component block: CLOSED at equation/ideal-op-amp level; preserve values.
- Twin upper-band rounded MFB/summer/LP2 ideal-equation realization: PASS (RMS 0.11846 dB, max 0.33327 dB at 5.291 kHz).
- Archived PARTS 4.03 TLE2074 small-signal cross-check: prior limited 28-point PASS, max deviation 0.0220 dB; not official model provenance or large-signal sign-off.
- Bassman P10R driver array and upper-band analytical work preserved.
- Bassman physical LF target remains OPEN because rear aperture geometry is not dimensioned.

## Next mandatory work

1. Obtain and inspect the official TI SLOJ114 model; verify its subcircuit name, pin order, model directives and ngspice compatibility.
2. Run the full Twin circuit with the official model at ±12 V; do not treat the archival PARTS 4.03 run as a substitute.
3. Close full-band gain/phase, output load, phase margin/stability, output swing/common-mode, offset accumulation, noise/distortion, slew/transient and temperature corners.
4. Re-run complete tolerance and paired mismatch checks with the selected real-device model.
5. Freeze TLE2074AIN only if the official-model and circuit gates pass; then complete the Twin schematic, priced THT BOM and 60 × 90 mm PCB/DRC.
6. Resume Bassman LF only after rear aperture dimensions or a declared reproducible geometry are available.

No fabrication release is authorized by R3.33.
