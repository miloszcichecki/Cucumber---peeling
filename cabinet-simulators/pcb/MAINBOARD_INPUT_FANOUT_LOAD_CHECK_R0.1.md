# MAINBOARD input fanout loading check R0.1
Date: 2026-12-08
Status: first-order analytical estimate; not a real-device validation.

## Circuit values used
- Twin: 47 nF series coupling capacitor followed by 31.0 kΩ to AGND.
- Bassman: 47 nF series coupling capacitor followed by 33.2 kΩ to AGND.
The active input stages following those nodes are high-impedance op-amp inputs in the validated R0.7 ideal-op-amp deck. For this first-order calculation, each branch is approximated as a series 47 nF capacitor plus its shunt resistor.
With one card populated, one Twin and one Bassman input are in parallel. With four cards populated, four of each are in parallel.

## Estimated input impedance seen by U6 BUFFER_OUT
| Frequency | One card | Four cards |
|---:|---:|---:|
| 20 Hz | 86.2 kΩ | 21.5 kΩ |
| 100 Hz | 23.3 kΩ | 5.83 kΩ |
| 500 Hz | 16.4 kΩ | 4.10 kΩ |
| 1 kHz | 16.1 kΩ | 4.03 kΩ |
| 10 kHz | 16.0 kΩ | 4.01 kΩ |
| 20 kHz | 16.0 kΩ | 4.01 kΩ |

At 1 kHz and four cards installed, a 1 Vrms BUFFER_OUT signal corresponds to approximately 0.25 mArms load current. At 2 Vrms it is approximately 0.50 mArms.
The guitar/input jack still sees the existing nominal 1 MΩ input resistance at U6's input. The approximately 4 kΩ value is the load on U6's output, not on the guitar pickup.

## What this estimate does not establish
This estimate omits PCB and cable capacitance, op-amp input capacitance, real-device output impedance, component tolerances, output current limiting and frequency-dependent output behavior. It does not prove TLE2071AIP stability into the eight-branch load, acceptable THD/noise or output swing, absence of high-frequency peaking, or behavior with future cards whose input impedances differ from R0.7.

Required next validation: simulate U6 as a real TLE2071AIP (or explicitly justified bounded model) driving the complete four-card fanout, with ±12 V rails and actual R0.7 input branches. Check AC response, transient response, output current, phase margin/peaking, clipping/headroom and reasonable component/load corners. Do not add branch resistors or alter cabinet filter values unless the test demonstrates a need and the user approves.
