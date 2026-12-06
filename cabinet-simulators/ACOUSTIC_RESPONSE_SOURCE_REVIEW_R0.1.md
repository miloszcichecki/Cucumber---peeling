# CAB FENDER — acoustic response source review R0.1

**Branch:** `cab-fender-twin-bassman`  
**Scope:** Twin Reverb 2x12 C12N and Tweed Bassman 5F6-A 4x10 P10R only.  
**Status:** SOURCE REVIEW COMPLETE / RESPONSE DIGITIZATION AND ANALOG FILTER SYNTHESIS OPEN.

## 1. Why this document exists

The existing R0.1 files establish the driver electrical models and parallel-array impedance equivalents. Those models are not acoustic cabinet transfer functions. This note separates the manufacturer loudspeaker response evidence from the electrical impedance work so that the later analog filters are not fitted to the wrong physical quantity.

No acoustic response or finished cabinet-simulator channel is declared PASS by this note.

## 2. Manufacturer response-curve sources

### Twin Reverb 2x12 — Jensen C12N 8 ohm

Use the Jensen/SICA C12N 8-ohm specification sheet, code ZJ06141:
- 12-inch, 50 W AES
- sensitivity 97.7 dB SPL (1 W / 1 m)
- Fs 113 Hz, Qms 7.52, Qts 1.02
- Re 6.05 ohm, Le 0.90 mH at 1 kHz
- published frequency-response plot: 20 Hz–20 kHz, measured on IEC baffle
- the manufacturer explicitly says the dip/notch around 400 Hz is typical of the IEC-baffle measurement

The plot is useful as a single-driver response baseline, but the 400 Hz notch must not automatically be interpreted as a feature of the Twin cabinet itself.

Source: https://www.electroharmonix.co.jp/jensen/img/vintage/c/jensen-c12n/jensen-c12n.pdf

### Tweed Bassman 5F6-A 4x10 — Jensen P10R 8 ohm

Use the Jensen/SICA P10R 8-ohm specification sheet, code ZJ05051:
- 10-inch, 25 W AES
- sensitivity 94.2 dB SPL (1 W / 1 m)
- Fs 97 Hz, Qms 14.83, Qts 1.62
- Re 6.68 ohm, Le 0.54 mH at 1 kHz
- published frequency-response plot: 20 Hz–20 kHz, measured on IEC baffle
- the manufacturer explicitly identifies the notch around 400 Hz as typical of the IEC-baffle measurement

The P10R response curve is a driver baseline, not a measured 4x10 cabinet response. The four-driver baffle and spatial summation must be treated separately.

Source: https://www.electroharmonix.co.jp/jensen/img/vintage/p/jensen-p10r/jensen-p10r.pdf

## 3. Cabinet geometry references — provisional only

### Twin Reverb 2x12
Fender's current '65 Twin Reverb specification gives an external envelope of approximately:
- width 26.5 in (673 mm)
- height 19.87 in (505 mm)
- depth 10.375 in (264 mm)

This is a reference envelope for the Twin family, not proof that every vintage Twin/C12N cabinet used identical internal dimensions, baffle thickness, speaker spacing or rear opening geometry.

Source: https://pl.fender.com/products/65-twin-reverb

### Tweed Bassman 5F6-A 4x10
A commonly documented 5F6-A reproduction envelope is approximately:
- width 23.5 in (597 mm)
- height 22.5 in (572 mm)
- depth about 9.25–10.5 in (235–267 mm)

The Ted Weber cabinet-dimensions sheet lists 5F6A as 4x10, 23.5 x 22.5 in, depth 9.25–10.25 in. Mojotone's reproduction is 23.5 x 22.625 x 10.5 in. These are reproduction references, not an authenticated factory drawing for a particular 1958–60 cabinet.

Sources:
- https://www.tedweber.com/media/cabdims.pdf
- https://mojotone.com/products/fender-tweed-bassman-4x10-combo-guitar-amp-cabinet

## 4. Correct modelling boundary — cabinet only

The two cabinet boards must reproduce one fixed, documented, mono cabinet-only tonal transfer function. Keep these source terms conceptually separate while building that target:

1. Individual-driver response from the manufacturer IEC-baffle plot.
2. Cabinet/enclosure contribution: front-baffle and rear-opening behaviour, cabinet depth, panel/enclosure loading, and open-back or ported low-frequency behaviour where supported by evidence.
3. The known electrical driver-array wiring and its effect on the equivalent driver/enclosure model.

Do not introduce a variable listening or microphone coordinate, centre-to-centre spatial comb-filter model, angle/axis response, microphone directionality, microphone distance, proximity effect, room response or reverberation. Those are outside both cabinet boards. A fixed cabinet-only target is not a claim that the mono filter reproduces every spatial position around a multi-driver cabinet.

Microphone simulation is a separate future module/board. The same microphone-simulator set and identical control scheme must be usable with either cabinet path. No microphone response may be silently folded into either cabinet profile.

The nominal electrical array impedances (4 ohm Twin, 2 ohm Bassman) are not line-output loads and must not be inserted as fixed resistors into the audio transfer path.

## 5. Electrical-model independent arithmetic check

The complex-impedance equations were independently recomputed from the R0.1 parallel-RLC equivalents. Results agree with the tabulated values to rounding:

| Frequency | Twin |Z| | Bassman |Z| |
|---:|---:|---:|
| 20 Hz | 3.0803 ohm | 1.6865 ohm |
| 50 Hz | 3.4792 ohm | 1.8329 ohm |
| 97 Hz | 9.4345 ohm | 15.2728 ohm |
| 100 Hz | 11.1236 ohm | 11.3886 ohm |
| 113 Hz | 24.2668 ohm | 3.5950 ohm |
| 1 kHz | 3.9483 ohm | 1.8347 ohm |
| 10 kHz | 28.4067 ohm | 8.6364 ohm |

This is an independent algebraic cross-check only. It does **not** convert the existing R0.1 deck into an ngspice PASS. The R0.1 impedance-calculation report correctly records ngspice execution as NOT RUN.

## 6. Next engineering gates

1. Digitize the two manufacturer SPL plots against their logarithmic frequency and dB axes, retaining the plotted values as approximate source data with explicit digitization uncertainty.
2. Establish baffle layout and driver centre spacing for each cabinet from a reliable drawing or clearly labelled reproduction geometry.
3. Establish one fixed cabinet-only mono reference target from documented driver and enclosure evidence; do not create position- or axis-dependent response curves.
4. Add a low-frequency cabinet/baffle model without treating Fs as a fixed electrical high-pass corner.
5. Fit the minimum-order analog filter topology to the resulting target curves, with separate Twin and Bassman coefficient sets.
6. Run the exact final decks in ngspice, export 401-point or denser AC data, compare against the digitized targets, and record max/RMS dB error before declaring either card validated.

**Release rule:** no final filter values, BOM, PCB release or PASS status until the acoustic target, complete analog transfer function, ±12 V op-amp limits, headroom and SPICE validation have all been checked.
