# AB763 tube socket pinout reference R0.1

**Purpose:** establish device-side socket numbering before assigning circuit nets to individual tube pins. This file records standard basing only; it does not yet claim which physical tube socket or triode section carries each signal-path stage.

**View convention:** pin numbers are viewed from the wiring side / underside of the chassis. Do not mix this with a top-view drawing.

## 9-pin dual triodes: 7025 / 12AX7 and 12AT7

The 7025/12AX7 and 12AT7 use the same B9A/9A electrode pin arrangement.

| Pin | Electrode / function |
|---:|---|
| 1 | Plate, triode section 2 |
| 2 | Grid, triode section 2 |
| 3 | Cathode, triode section 2 |
| 4 | Heater |
| 5 | Heater |
| 6 | Plate, triode section 1 |
| 7 | Grid, triode section 1 |
| 8 | Cathode, triode section 1 |
| 9 | Heater centre tap |

For 6.3 V heater operation, pins 4 and 5 are tied together and the 6.3 V supply is applied between that pair and pin 9. For 12.6 V operation, the heater supply is applied between pins 4 and 5, with pin 9 unused. The factory Twin uses the 6.3 V heater winding.

**Important naming note:** some schematics call the sections A/B in the opposite order from the physical pin grouping used by a particular symbol library. The netlist must therefore use physical pin numbers (1–9) and must not infer pin numbers from the letter A or B alone.

## 8-pin output tubes: 6L6GC

| Pin | Electrode / function |
|---:|---|
| 1 | No connection on many 6L6GC versions; metal-shell connection on some earlier metal 6L6 types |
| 2 | Heater |
| 3 | Plate / anode |
| 4 | Screen grid G2 |
| 5 | Control grid G1 |
| 6 | No connection |
| 7 | Heater |
| 8 | Cathode and beam-forming / suppressor structure |

The 6L6GC heater is 6.3 V between pins 2 and 7. The factory Twin layout shows individual output-tube socket wiring; the four socket identities and their phase/pair assignments must still be traced before assigning net names.

## What this reference does not establish

- Which physical 7025 socket is the Vibrato preamp, Normal preamp, or shared dry-mix/reverb-recovery bottle.
- Which 12AT7 socket is the reverb driver versus the phase inverter.
- Which triode half (pins 1–3 or 6–8) is used for each half-stage in the C-FD circuit.
- Which 6L6GC sockets form each push-pull side and their exact OT-primary lead assignment.
- Heater string routing, twist, grounding/reference and phase.

These are to be resolved by correlating the C-FD electrical schematic with the matching C-FD layout. No tube-stage endpoint is considered closed merely because the generic basing is known.

## Sources

- RCA 12AT7 data sheet (1954), basing 9A: https://www.drtube.com/datasheets/12at7-rca1954.pdf
- RCA 12AX7/7025 basing cross-check: https://www.r-type.org/exhib/aaq0672.htm
- RCA 6L6-GC data sheet (1960), basing 7AC: https://www.robkalmeijer.nl/techniek/electronica/datasheets/6/6l6gc.pdf
- Governing factory context remains Fender C-FD schematic and matching layout; see the source register.
