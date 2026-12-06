# CAB-FENDER first-order cabinet target model R0.1

**Scope only:** CAB-F1 Twin Reverb 2×12 C12N and CAB-F2 Tweed Bassman 5F6-A 4×10 P10R. No other cabinet family. No microphone, microphone position, axis, proximity, room or capture-chain response is included.

## 1. New evidence correction

The P10R graph source is now the manufacturer-format Jensen/SICA 8 Ω sheet ZJ05051 dated 30 January 2015. Its T/S values match the current Jensen 8 Ω P10R specification (Fs 97 Hz, Qts 1.62, Re 6.68 Ω, Qms 14.83, Vas 27.4 L, Mms 15.2 g, Cms 177 µm/N, Bxl 5.83 Tm, Sd 330.1 cm², Le 0.54 mH). The 2011 P10R sheet remains legacy-only and is excluded from the current target. The 2015 chart is still a visual read-off with ±2–4 dB uncertainty, not raw measurement data.

C12N continues to use the 2016 ZJ06141 8 Ω graph, whose T/S values match the current Jensen 8 Ω C12N baseline. Both curves are IEC-baffle driver measurements. The narrow ~400 Hz notch is explicitly identified by Jensen/SICA as an IEC-baffle measurement feature and must not be copied as a cabinet notch.

## 2. First-order geometry correction

A reproducible, deliberately simple cabinet scenario has been generated in `CABINET_TARGET_PROVISIONAL.csv` using `scripts/generate_cabinet_target_provisional.py`.

### 2.1 Baffle-diffraction comparison

The simple shelf approximation is:

`B(f,W) = -6 / (1 + (f / f_b)^2)`, with `f_b = 115/W` and W in metres.

The correction applied to the manufacturer curve is the difference between the reproduction baffle and the corresponding standard test-baffle proxy:

`ΔB(f) = B(f,W_cab) - B(f,W_IEC)`.

- Twin reproduction baffle width 0.6223 m: f_b ≈ 184.8 Hz.
- Bassman reproduction baffle width 0.5334 m: f_b ≈ 215.6 Hz.
- IEC/AES standard-baffle width proxies: 2.475 m for 12-inch and 2.065 m for 10-inch drivers.

The standard-baffle dimensions are based on the AES2-1984 (r2003) preferred LF driver measurement baffle table, which scales the IEC 268-5 dimensions. This is a proxy for the Jensen IEC/DIN test fixture, not proof that the exact Jensen fixture dimensions are identical. Therefore ΔB is an engineering estimate, not a measured correction.

### 2.2 Open-back low-frequency term

A first-order dipole asymptote is used only as a transparent low-frequency scenario:

`H_dip(f) = f / sqrt(f² + f_c²)`.

The effective path proxy is defined as `L_eff = baffle_width + 2 × cabinet_depth`, giving:
- Twin: L_eff = 1.1563 m, nominal f_c = c/(2πL_eff) = 47.21 Hz.
- Bassman: L_eff = 1.0674 m, nominal f_c = 51.14 Hz.

A ±20% path-length scenario is swept. This is **not** a recovered acoustic path or a validated rear-opening model. Actual rear aperture dimensions, split-panel positions, side/top/bottom panel thickness, internal dimensions and observation angle remain unknown. The term exists to expose sensitivity, not to assert an exact cabinet corner.

### 2.3 Array sensitivity

For identical drivers, equal phase, broadside on-axis, free-field and fixed total electrical power:
- Twin 2× C12N: 100.71 dB SPL at 1 W total / 1 m.
- Bassman 4× P10R: 100.22 dB SPL at 1 W total / 1 m.

These are ideal coherent reference values. They are a gain-budget reference only; the normalized target CSV does not add them to the EQ curve. Real driver spread, power compression, mutual coupling, room and off-axis array interference are not represented.

## 3. Provisional target result

At 100 Hz, the geometry model contributes approximately:
- Twin: ΔB ≈ −3.58 dB, open-back term ≈ −0.86 dB, total ≈ −4.44 dB.
- Bassman: ΔB ≈ −3.52 dB, open-back term ≈ −1.00 dB, total ≈ −4.52 dB.

At 1 kHz the correction is close to 0 dB by normalization. The model therefore adds a modest low-mid contour and a bounded LF dipole slope without inventing a narrow cabinet notch or a microphone signature.

The CSV includes nominal and min/max scenario targets, with the original driver graph read-off uncertainty propagated into the target bounds. All rows remain PROVISIONAL.

## 4. Electrical-design consequence

The previous Sallen–Key high-pass candidates (C12N 113.68 Hz/Q 1.0204; P10R 96.46 Hz/Q 1.6129) are valid as isolated idealized resonance-stage arithmetic and nominal AC testbench results. They are **not to be blindly cascaded on top of the complete manufacturer driver-response curve**, because that would double-count the driver's acoustic LF resonance. The complete CAB response network must be fitted to the total target as one system, or the LF resonance stage must be explicitly separated from the target curve before fitting.

## 5. What is and is not complete

Established:
- current-compatible C12N and P10R driver data sources;
- separate normalized driver response curves with explicit read-off uncertainty;
- documented reproduction baffle dimensions;
- reproducible baffle-step difference and open-back LF scenario;
- ideal array sensitivity reference values.

Still open:
- exact historical cabinet geometry and rear-opening dimensions;
- actual driver centre coordinates and baffle cut-outs;
- measured cabinet-only complex response/phase;
- baffle flex, panel resonances, grille and damping;
- observation distance/angle and source/load/signal-level contract;
- final analog filter fitting, actual op-amp macromodel, tolerance-corner SPICE, noise/THD/headroom/stability;
- full CAB-FENDER schematic, BOM and PCB.

This is a defensible first-order cabinet model for continued synthesis, not a measured reproduction or release-ready design. Keep the two branches electrically independent and do not fold any MIC behavior into this target.


## 6. Reproduction shell construction update

Public reproduction construction descriptions now provide a provisional wall-thickness envelope for both profiles: 3/4-inch solid-pine shell walls and 1/4-inch Baltic-birch two-piece rear panels. Combined with the TAD external dimensions and the documented baffle thicknesses, this yields geometric internal-box estimates:

| Profile | Estimated internal W × H × D | Geometric box volume |
|---|---:|---:|
| Twin 2×12 | 625.9 × 469.9 × 247.95 mm | 72.925 L |
| Bassman 4×10 | 536.9 × 558.9 × 251.125 mm | 75.356 L |

These are reproduction-derived geometric estimates only. The volumes are **not sealed-box acoustic volumes** because both cabinets are open-back. The rear-panel split dimensions, actual opening area, exact panel positions, braces and leakage paths remain unknown. Values are recorded in CABINET_GEOMETRY_MODEL.csv and SOURCE_MANIFEST.csv.
