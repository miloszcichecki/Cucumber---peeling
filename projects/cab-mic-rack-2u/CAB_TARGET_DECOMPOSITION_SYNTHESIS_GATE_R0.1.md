# CAB-FENDER target decomposition and next synthesis gate R0.1

**Date:** 2026-12-06  
**Scope:** CAB-F1 Twin Reverb 2x12 C12N and CAB-F2 Tweed Bassman 5F6-A 4x10 P10R only.

## 1. Source-data inspection

The current `CABINET_TARGET_PROVISIONAL.csv` is already a composite, normalized cabinet target. It combines the visual-read-off driver response, the provisional baffle-step term and the bounded open-back LF scenario. It is not a flat baseline to which the fitted +12 dB presence bell may be blindly added.

At the tabulated points:
- CAB-F1 has +9.96 dB at 2 kHz and +7.98 dB at 2.5 kHz relative to 1 kHz.
- CAB-F2 has +8.94 dB at 2 kHz, +9.97 dB at 2.5 kHz and +10.99 dB at 4 kHz relative to 1 kHz.
- Around the low-mid region, excluding the known IEC-baffle 400 Hz notch from fitting, CAB-F1 is about -4.5 to -4.7 dB at 315–500 Hz; CAB-F2 is about -2.8 to -3.9 dB at 315–500 Hz. These are broad target contours, not instructions to insert an extra narrow notch.

The apparent +12 dB presence fit is a boundary result from fitting an equivalent section to sparse, uncertain visual-read-off data. It must not be added as another +12 dB stage on top of the composite target. The target curve itself remains provisional with approximately ±2–4 dB driver read-off uncertainty.

## 2. Correct implementation objective

For each profile, synthesize the *complete loaded transfer* so that:
- the 1 kHz gain is the 0 dB normalization reference;
- the measured/simulated response follows the composite target envelope, not the isolated bell-section gain;
- the presence peak is represented once only;
- low-mid shaping is broad and smooth;
- the IEC-baffle 400 Hz notch is not encoded as a cabinet feature;
- all intermediate stage peaks remain within the selected amplifier's guaranteed output swing.

## 3. Profile-specific target distinctions

| Feature | CAB-F1 Twin / C12N | CAB-F2 Bassman / P10R |
|---|---:|---:|
| LF open-back nominal corner in current geometry model | 47.21 Hz | 51.14 Hz |
| HP2 fitted equivalent f0 | 112.97 Hz | 119.60 Hz |
| Low-mid broad region | approx. -4.5 dB at 315–500 Hz | approx. -2.8 to -3.9 dB at 315–500 Hz |
| Upper-mid peak in composite target | +9.96 dB @ 2 kHz | +9.97 dB @ 2.5 kHz; +10.99 dB @ 4 kHz |
| LP4 fitted equivalent corner | 8.282 kHz | 7.245 kHz |

The LF and upper-mid values above are target-model outputs, not measured cabinet response. The 47/51 Hz values are parameters of the provisional open-back geometry scenario and must not be confused with driver resonance or a measured cabinet cutoff.

## 4. Gain allocation decision

The prior equal-RC Sallen-Key HP2 + LP4 candidate is not a valid production cascade because its passband gain is approximately +15 dB before other shaping. Do not retain that gain and attempt to correct it only with an output pad.

Next topology comparison:
1. unity-passband MFB sections for HP2 and LP4 where stable, realizable component ratios can be demonstrated;
2. passive RC contour networks buffered at defined points;
3. a mixed passive/active implementation if it reduces internal peak level and interaction.

No exact component values are approved by this note. A topology only advances after loaded nodal analysis and ngspice AC results agree.

## 5. Required next synthesis calculations

For both independent branches, calculate and report:
- exact transfer equations including source resistance and 100 kOhm nominal load, plus 10 kOhm load sensitivity;
- component values and E-series rounding for each candidate topology;
- 10 Hz–40 kHz magnitude and phase;
- internal node peak levels for a provisional +4 dBu input, with the input contract explicitly marked provisional;
- nominal and 1% resistor / 5% capacitor corners;
- op-amp output swing, common-mode range, slew and GBW checks for both +12 V single-supply (VREF=+6 V) and ±12 V operation.

## 6. Release state

This is a target-decomposition and design-gate note only. It does not claim that either cabinet simulator is complete. Complete loaded circuits, actual op-amp macromodel validation, tolerance/phase/stability results, schematics, BOMs, PCB and release checks remain OPEN.
