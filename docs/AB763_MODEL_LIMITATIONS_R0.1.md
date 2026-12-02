# AB763 C-FD simulation model boundaries — R0.1

**Date:** 2026-12-02  
**Purpose:** distinguish factory-established circuit topology from engineering surrogate parameters used to make the first complete ngspice reference run executable.

## 1. Primary-source circuit topology

The following are transcribed from the factory AB763 C-FD schematic and matching layout and are not inferred from replacement designs:
- two input channels and their four normalled input jacks;
- V1/V2 first and second preamp stages and their 7025 sockets;
- Normal and Vibrato tone-stack topology and the switched bright capacitors;
- V3 paralleled 12AT7 reverb driver, TR4/tank send and tank return;
- V4 7025 reverb recovery and dry/wet mix driver;
- V5 12AX7 optical tremolo oscillator and lamp-driver path;
- V6 12AT7 long-tailed-pair phase inverter;
- four 6L6GC output valves, 470 Ω screen resistors, 1.5 kΩ grid stoppers and two 220 kΩ bias-return branches;
- TR3 secondary, 4 Ω speaker interface, SPKR and EXT SPKR connectors;
- HT rectifier topology, 2 × 70 µF / 350 V series reservoir, 220 kΩ balancing resistors, choke, 1 kΩ and 4.7 kΩ dropping resistors and 20 µF B/C/D filters;
- 6.3 VAC heater distribution and pilot lamp;
- 470 Ω / 1 W bias feed resistor, negative rectifier, 50 µF bias filter, 10 kΩ-L control, 27 kΩ return leg and approximately −52 V output-grid bias line;
- NFB topology: 820 Ω from speaker hot to NFB node, 100 Ω to ground, 22 kΩ to PI tail junction, 470 Ω PI cathode link and 0.1 µF path to V6 pin 2.

## 2. Semiconductor/tube models

The 12AX7, 12AT7 and 6L6GC single-triode/beam-tetrode models are imported from the CC0 model collection in TheAnalogMaker/circuit-codex. They are behavioural models suitable for initial operating-point and small-signal work, not a universal model of every production tube.

Known limitations:
- no grid-current conduction model in the imported v0 tube models;
- no heater warm-up or heater-cathode leakage model;
- no tube ageing, microphonics, noise, gas current or production-lot Monte Carlo in R0.1;
- the 6L6GC screen-current and high-voltage extrapolation are approximate;
- 12AT7 operation in the reverb driver is extrapolated beyond portions of published datasheet operating regions;
- all tube models require validation against the factory voltage chart and plausible production spread before use for final clipping/power claims.

## 3. Transformer and choke surrogates

The C-FD drawing gives Fender transformer part numbers but not complete winding R/L/leakage/capacitance tables. The current R0.1 decks therefore use explicit surrogates:

| Part | Factory identity | R0.1 surrogate | Boundary |
|---|---|---|---|
| TR1 | 125P34A / export 125P34AX | 340-0-340 VAC HT sources, 48 VAC provisional bias tap, 6.3 VAC CT heater source, 12 Ω HT half-winding source resistance | The C-FD drawing does not provide complete transformer regulation/DCR data; 48 VAC bias is a provisional cross-check, not a measured winding value |
| TR2 | 125C1A | 4 H, 40 Ω DCR | 4 H is a secondary cross-check; 40 Ω is a fitted proxy |
| TR3 | 125A29A | 4.2 kΩ:4 Ω nominal reference ratio, 10 H per primary half, 38 mH secondary, 30 Ω per primary half, 0.2 Ω secondary, k=0.999 | No original winding resistance, leakage, capacitance or measured frequency-response curve supplied by C-FD |
| TR4 | 125A20B | 25 kΩ:8 Ω nominal reference ratio, 40 H primary, 12.8 mH secondary, 4.7 kΩ effective primary DC feed resistance, 0.2 Ω secondary, k=0.999 | 4.7 kΩ is a fitted DC operating-point proxy, not a measured TR4 winding DCR |

The TR3 dot convention is chosen to produce the negative-feedback sign required by the complete phase chain. The factory schematic does not print an explicit winding-dot convention; the polarity comparison deck is used to verify the sign. Numerical phase margin and gain margin are not claimed until the loop-return test is complete.

## 4. Speaker cabinet surrogate

The C-FD drawing establishes a two-driver 4 Ω cabinet interface but does not identify a unique factory-fitted speaker model. R0.1 uses two identical 8 Ω nominal driver proxies in parallel:
- R0.1 used a rough 90 Ω / 126 mH / 15.7 µF branch. R0.4 replaces that with the C12N-derived 42.5 Ω / 7.221 mH / 273.28 µF parallel motional branch.

This was the R0.1 rough frequency-dependent proxy. R0.4 supersedes it with two Jensen C12N 8 Ω datasheet-derived electrical models in parallel: Re=6.05 Ω, Le=0.9 mH, and a parallel motional RLC using R=42.5 Ω, L=7.221 mH, C=273.28 µF. The RLC values are derived from published 8 Ω Thiele-Small data (Fs=113 Hz, Mms=29.9 g, Cms=66 µm/N, Bl=10.46 Tm); the published R_ES=42.5 Ω is used nominally and the Qms/Qes cross-check gives 38.8 Ω. This is a documented reference-speaker candidate, not an identification of the original C-FD factory drivers. It remains an electrical model, not a complete electro-acoustic cabinet model.

## 5. Reverb tank surrogate

The C-FD drawing shows an external reverb tank and TR4 but does not identify a unique tank model. R0.1 uses:
- 8 Ω nominal input port;
- 2.25 kΩ nominal return port;
- current-transfer gain 0.001;
- output-coil R/L plus three damped RLC modes centred approximately at 92 Hz, 339 Hz and 1.07 kHz.

This is a stable frequency-dependent two-port placeholder for whole-system integration. It is not a validated Accutronics 4AB3C1B, Gibbs or other exact spring-tank model. The tank's spring dispersion, decay distribution, input/output coil inductance and cable loading remain to be characterized against an identified tank or measurements.

## 6. Control positions in R0.1

The audio deck uses one repeatable nominal setting, not a full control sweep:
- Bass, Middle, Treble: 50%;
- Volume: 50% audio-taper approximation;
- Bright: ON;
- Reverb: 50%;
- Intensity: 50%;
- Speed: 50%;
- Vibrato pedal: CLOSED-to-ground (oscillator enabled);
- Reverb pedal: OPEN (wet return enabled);
- Input 1 active, Input 2 empty on each channel.

The control values and taper approximations must be swept in later characterization.

## 7. Analysis scope

- `AB763_FACTORY_REFERENCE_AUDIO_R0.1.cir`: full signal topology with charted DC rails; operating point, AC sweep and 1 kHz transient.
- `AB763_FACTORY_REFERENCE_FULL_R0.1.cir`: integrated 50 Hz HT rectifier/filter, bias rectifier, heater loads, full signal path, output stage, transformer/speaker and reverb/tremolo surrogates; transient startup and settled-window measurements.
- `AB763_NFB_REVERSED_POLARITY_R0.1.cir` and `AB763_NFB_OPEN_LOOP_R0.1.cir`: compare NFB polarity and open-loop gain.

A successful ngspice process exit is only a parser/solver execution result. It is not a PASS of historical accuracy, stability, full-power capability or production tolerances. Those claims require measured node values, frequency/phase analysis, corner runs and validated transformer/speaker/tank models.
