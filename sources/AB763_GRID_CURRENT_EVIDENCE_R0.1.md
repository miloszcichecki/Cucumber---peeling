# AB763 control-grid and screen-grid current evidence — R0.1

**Date:** 2026-12-03  
**Scope:** original Fender Twin Reverb AB763 tube set only. No substitute tube data is used.  
**Purpose:** identify source-backed grid-current evidence and prevent the current CC0 v0 models from being mistaken for grid-current-capable models.

## 1. Exact tube positions in the current factory-reference deck

The integrated R0.7 deck uses these device types:

| Socket(s) | Factory tube designation | Model currently instantiated | Function |
|---|---|---|---|
| V1, V2, V4 | 7025 | 12AX7 model | preamp / recovery / mix triodes |
| V3 | 12AT7 | 12AT7 model, both sections paralleled | reverb driver |
| V5 | 12AX7 | 12AX7 model | tremolo oscillator and lamp driver |
| V6 | 12AT7 | 12AT7 model | long-tailed-pair phase inverter |
| V7–V10 | 6L6GC | 6L6GC model | push-pull output quartet |

The 7025 must remain explicitly identified as the factory low-noise tube designation at V1/V2/V4. The present 12AX7 behavioural model is a proxy for the 7025 family, not evidence that the factory specified an arbitrary 12AX7 replacement. No 12AU7, 5751, 12AT7-for-12AX7, EL34, 5881 or other substitute data is imported into this audit.

## 2. What the actual sources establish

### 7025 (V1, V2, V4)

The 7025/12AX7WA manufacturer specification gives **maximum reverse grid current 0.2 µA** at:
- heater 6.3 V or 12.6 V;
- plate 250 V;
- grid −2.0 V;
- grid-circuit resistance 1.0 MΩ.

This is a reverse/leakage-current specification at a negative grid bias. It is **not** a forward grid-current curve and must not be used as the current when the grid is driven positive.

Source: 7025/12AX7WA electrical specification, page 2:  
https://dogitary.pl/data/links/cc71db3e83a9a27ff14846150fad4b54/5261_3583.pdf

### 12AX7 (V5)

The current source set does not yet include a separate 12AX7-specific forward grid-current curve for the exact factory V5 designation. Do not copy the 7025 reverse-leakage number into a positive-grid conduction model as if it were a measured forward characteristic. The existing 12AX7 model has no grid-current element.

### 12AT7 (V3, V6)

RCA's 12AT7 data sheet (March 1, 1954) provides Class A1 plate operating points for each section (100 V / 270 Ω / 3.7 mA and 250 V / 200 Ω / 10 mA) and the associated transconductance values. It does **not** provide a numeric forward control-grid-current curve in the retrieved tabulated data. The GE ET-T1440 sheet likewise gives Class A1 operating characteristics, but no usable numeric forward-grid-current table was established in this audit.

Therefore:
- do not assign a made-up DC grid current to V3 or V6;
- do not use 12AX7/7025 grid-current data as a substitute for 12AT7;
- keep the 12AT7 grid-current model status OPEN pending an exact 12AT7 manufacturer curve or a measured tube sample.

Sources:
- RCA 12AT7, March 1, 1954: https://tubedata.jp/sheets/049/1/12AT7.pdf
- GE 12AT7 ET-T1440, page 2 onward: https://electronics-diy.com/pdf/12AT7.pdf

### 6L6GC (V7–V10)

The RCA 6L6GC documentation distinguishes control grid G1 from screen grid G2. Its Class A1 pentode operating table gives, for one tube at 250 V plate / 250 V screen / −14 V G1:
- zero-signal plate current: 72 mA;
- maximum-signal plate current: 79 mA;
- zero-signal screen current: 5.0 mA;
- maximum-signal screen current: 7.3 mA.

These **screen-grid G2 currents are not control-grid G1 currents**. In the intended AB1 region the control grid remains negative and the ideal control-grid current is approximately zero; this does not define the positive-grid current under overload.

RCA's 6L6GC AB2 table provides a useful *boundary reference* for grid-current operation, but it is a different operating class and must not be substituted as the AB763 nominal operating point. For two tubes, the cited AB2 data gives 360 V plate, 270 V screen, −22.5 V grid, 72 V peak grid-to-grid drive, 88 mA zero-signal plate current, 205 mA maximum-signal plate current, 5 mA zero-signal screen current and 16 mA maximum-signal screen current. It does not provide a complete time-domain G1 current waveform for the AB763 circuit.

Sources:
- RCA 6L6GC ET-T1515A, AB2 table: https://frank.pocnet.net/sheets/093/6/6L6GC.pdf
- RCA 6L6GC sheet, Class A1/AB1 characteristics: https://tube-data.com/sheets/049/6/6L6GC.pdf

## 3. Consequence for the present SPICE models

The currently included files `models/12ax7.inc`, `models/12at7.inc` and `models/6l6gc.inc` explicitly state that they contain **no grid-current model**. The 6L6GC model includes an approximate G2 screen-current branch, but no G1 conduction branch. The current R0.7 integrated deck therefore cannot produce physically valid positive control-grid current during overdrive.

Do not label the current grid-current behaviour PASS. Do not infer G1 current from plate current, screen current, grid-leak resistor current, or a different tube's datasheet.

## 4. Correct next engineering action

1. Preserve the existing R0.7 deck and the successful AC/transient diagnostics unchanged.
2. Obtain original manufacturer grid-current curves or direct measurements for the exact 7025, 12AX7, 12AT7 and 6L6GC types, with the electrode voltages and test conditions recorded.
3. For 6L6GC, extract G1 current only from an exact 6L6GC G1-current characteristic or a validated exact-type model; retain G2 screen current as a separate quantity.
4. For 7025/12AX7/12AT7, distinguish reverse grid leakage from positive-grid conduction. A reverse-leakage limit is not a forward-conduction model.
5. Add grid-current branches only after the source data are sufficient, then validate DC operating points and large-signal blocking/recovery in the complete amplifier.

**Status:** source audit PARTIAL; forward G1 current model NOT BUILT; grid-current validation NOT RUN. No substitute tube currents accepted.
