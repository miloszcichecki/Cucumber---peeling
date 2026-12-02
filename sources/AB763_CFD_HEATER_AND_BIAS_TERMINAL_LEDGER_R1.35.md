# AB763 C-FD heater and fixed-bias terminal ledger — R1.35

**Date:** 2026-12-02  
**Primary authority:** Fender Twin Reverb AB763 C-FD chassis layout and electrical schematic  
**Supplementary:** standard manufacturer tube basing data for 12AT7, 12AX7, 7025 and 6L6GC

## 1. Heater source and reference

The factory drawing identifies the 6.3 V heater pair and pilot lamp feed and calls out the internal ground reference. The layout shows the green heater conductors distributed to the valve sockets and pilot lamp.

Canonical net names:
- H1: one 6.3 VAC heater leg;
- H2: the other 6.3 VAC heater leg;
- HCT: heater winding reference/centre connection, bonded to chassis ground as shown by the factory internal-ground connection.

H1/H2 are AC legs; exchanging them does not alter the electrical circuit. The tube basing determines which socket pins receive the two legs.

## 2. Per-socket heater pin map

| Factory valve designator | Valve | H1 connection | H2 connection | Heater arrangement |
|---|---|---|---|---|
| V1 | 7025 | Pins 4 and 5 strapped together | Pin 9 | 6.3 V parallel-heater connection |
| V2 | 7025 | Pins 4 and 5 strapped together | Pin 9 | 6.3 V parallel-heater connection |
| V3 | 12AT7 | Pins 4 and 5 strapped together | Pin 9 | 6.3 V parallel-heater connection |
| V4 | 7025 | Pins 4 and 5 strapped together | Pin 9 | 6.3 V parallel-heater connection |
| V5 | 12AX7 | Pins 4 and 5 strapped together | Pin 9 | 6.3 V parallel-heater connection |
| V6 | 12AT7 | Pins 4 and 5 strapped together | Pin 9 | 6.3 V parallel-heater connection |
| V7 | 6L6GC | Pin 2 | Pin 7 | 6.3 V heater |
| V8 | 6L6GC | Pin 2 | Pin 7 | 6.3 V heater |
| V9 | 6L6GC | Pin 2 | Pin 7 | 6.3 V heater |
| V10 | 6L6GC | Pin 2 | Pin 7 | 6.3 V heater |

For the six noval valves, pins 4 and 5 are physically strapped and form one heater terminal; pin 9 is the other. This is the standard 6.3 V connection, not the 12.6 V series connection. The four 6L6GC heaters use pins 2 and 7.

The pilot lamp is connected across H1/H2 in parallel with the heater distribution. The factory drawing does not require a separate heater ground connection at each socket; the reference is the transformer internal-ground/centre connection.

## 3. Heater load used in the integrated SPICE deck

The tube models do not simulate heater filaments. R0.1 therefore represents each filament as a hot-resistance load, retaining each socket and pin connection explicitly:
- each 6L6GC: 7 Ω nominal (6.3 V / 0.90 A);
- each 12AT7/12AX7/7025: 21 Ω nominal (6.3 V / 0.30 A);
- pilot lamp: 42 Ω nominal (6.3 V / 0.15 A).

Total nominal current is approximately 5.55 A. These are hot-state equivalent loads; warm-up/inrush and filament temperature dependence are not included.

The R0.1 integrated run uses two 3.15 VAC RMS half-winding sources in opposite phase, with the centre/reference at ground, to produce 6.3 VAC RMS across H1/H2. The small source series resistances are numerical/winding proxies, not factory winding-DCR measurements.

## 4. Fixed-bias circuit

Factory layout topology:
1. TR1 bias tap;
2. 470 Ω / 1 W series resistor;
3. single rectifier diode;
4. electrolytic bias filter, positive terminal at ground and negative terminal at the negative raw-bias node;
5. 10 kΩ-L bias control;
6. 27 kΩ return leg to ground;
7. adjustable negative output-grid bias line, approximately −52 V;
8. two 220 kΩ grid-return branches, one for each push-pull phase group.

The negative rectifier orientation is: diode anode at the negative reservoir node and cathode toward the transformer AC lead. This charges the filter capacitor negative with respect to chassis. Do not reverse the electrolytic polarity.

The 2.2 MΩ tremolo oscillator stop/jump-start path is referenced to the raw negative-bias node, not to an arbitrary ground or the adjusted output-grid wiper.

### Bias filter value boundary

The C-FD electrical schematic copy specifies 50 µF / 75 V; the matching factory-layout reproduction specifies 50 µF / 50 V. Capacitance is closed at 50 µF, while the printed voltage rating differs by drawing/revision. The R0.1 simulation uses 50 µF nominal. Use at least 75 V (preferably 100 V) for a modern replacement.

### Bias tap boundary

The C-FD layout identifies the bias supply connection and the adjusted approximately −52 V line but does not unambiguously state the transformer tap's RMS voltage. R0.1 uses 48 VAC as a provisional cross-checked tap candidate, not as a factory-measured TR1 specification. The 10 kΩ-L control is modelled as a common bias adjust: its wiper feeds both 220 kΩ grid-return branches, with the 27 kΩ leg returning the lower end to ground. The pot setting is represented as two resistors (4.3 kΩ + 5.7 kΩ) selected to reproduce approximately −52 V under the modelled load; this is a simulation setting, not a claim about the physical pot's exact shaft position.

## 5. R0.1 integrated-run observations

The first integrated run, before the final heater/bias diagnostics were added, measured:
- adjusted grid-bias bus approximately −52 V after calibration;
- heater current approximately 5.53 A with the source series-resistance proxy;
- heater voltage approximately 6.29 V RMS after reducing the proxy source resistance.

These are ngspice model results, not physical measurements of a surviving Fender chassis.

## 6. Evidence boundaries

- Individual noval heater pin assignments and 6L6GC heater pin assignments: standard manufacturer basing, applied to the socket identities in the factory C-FD layout.
- Heater bus distribution, pilot lamp and internal-ground reference: factory C-FD layout/schematic.
- Bias topology and resistor values: factory C-FD layout/schematic.
- Bias capacitor: 50 µF; voltage rating discrepancy 50 V layout vs 75 V schematic.
- Bias tap RMS voltage: not unambiguously printed; 48 VAC is a provisional model input.
- Bias diode manufacturer/type: not printed; generic silicon diode used.
- Heater filament warm-up, transformer regulation and winding DCR: not part of R0.1.

## 7. Primary drawings

- Factory AB763 C-FD schematic: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763.pdf
- Matching factory AB763 C-FD layout: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf
