# AB763 pin-to-net closure increment — R1.21

**Date:** 2026-12-02  
**Branch:** `main`  
**Primary electrical source:** Fender Twin Reverb AB763 C-FD schematic  
https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763.pdf  
**Physical corroboration:** matching C-FD layout  
https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf

This increment converts already-established tube basing and block topology into a socket-pin ledger. It deliberately does not invent physical socket-to-transformer assignments where the factory drawing/layout evidence available in the repository has not yet been resolved at terminal level.

## 1. Scope reconciliation

The canonical reference remains the complete factory AB763 system defined in `docs/PROJECT_BRIEF.md` and `docs/VALIDATION_PROTOCOL.md`: Normal and Vibrato channels, reverb, tremolo, original PSU/bias/heaters, PI, four 6L6GC, OT, NFB and frequency-dependent two-speaker cabinet load.

Some older rows in `circuits/reference/AB763_COMPONENT_TRANSCRIPTION_REGISTER_R0.1.csv` still label Normal, reverb and tremolo blocks as “excluded”. Those labels are stale legacy product-scope annotations and must not be interpreted as exclusions from the factory-reference reconstruction. The register is not yet a canonical complete-netlist endpoint ledger.

## 2. Small-signal socket pin matrix

All B9A dual-triode sockets use the same physical basing. Section A is pins 1/2/3; section B is pins 6/7/8.

| Socket | Factory role | Pin 1 | Pin 2 | Pin 3 | Pin 6 | Pin 7 | Pin 8 | Heater pins |
|---|---|---|---|---|---|---|---|---|
| V1 | 7025 Normal | A plate — trace D rail/load endpoint | A grid — Normal input network | A cathode — first-stage cathode network | B plate — trace D rail/load endpoint | B grid — Normal second-stage drive | B cathode — shared node A | 4/5/9; exact winding terminals/reference OPEN |
| V2 | 7025 Vibrato | A plate — D rail/100k load | A grid — two 68k input paths | A cathode — 1.5k/25uF network | B plate — D rail/100k load | B grid — Vibrato volume wiper | B cathode — shared node A | 4/5/9; exact winding terminals/reference OPEN |
| V3 | 12AT7 reverb driver | A plate — B rail/driver-transformer primary | A grid — 500pF send / 1M reference network | A cathode — shared driver cathode network | B plate — same paralleled driver plate node | B grid — same paralleled grid node | B cathode — same shared cathode node | 4/5/9; exact winding terminals/reference OPEN |
| V4 | 7025 reverb recovery / dry mix | A plate — recovery load; exact endpoint trace | A grid — tank return network | A cathode — shared node E | B plate — D rail/100k load | B grid — dry/reverb mix-driver input | B cathode — shared node E | 4/5/9; exact winding terminals/reference OPEN |
| V5 | 12AX7 tremolo | A plate — oscillator network | A grid — oscillator network | A cathode — oscillator network | B plate — lamp-driver network | B grid — oscillator/lamp-driver coupling | B cathode — lamp-driver network | 4/5/9; exact winding terminals/reference OPEN |
| V6 | 12AT7 long-tailed-pair PI | A plate — one of 82k/100k loads; side assignment OPEN | A grid — 1nF PI input path | A cathode — shared 470R/tail junction | B plate — other of 82k/100k loads; side assignment OPEN | B grid — second 1M grid-reference branch; exact signal endpoint OPEN | B cathode — shared 470R/tail junction | 4/5/9; exact winding terminals/reference OPEN |

**Important qualification:** this is a pin-function and known-net allocation matrix, not a claim that every row is fully traced. “D rail”, “B rail”, shared nodes A/E and named component networks are source-traced at block/value level in R1.17–R1.20; the remaining exact terminal/lug endpoints stay OPEN until the source image is traced at sufficient resolution.

## 3. Output socket pin matrix

Standard 6L6GC basing:

| Physical placeholder | Pin 2 | Pin 3 | Pin 4 | Pin 5 | Pin 6 | Pin 7 | Pin 8 |
|---|---|---|---|---|---|---|---|
| OT1_OUT_A | Heater leg 1 | One TR3 primary end — phase group not yet assigned | Individual 470R screen resistor → B rail | Individual 1.5k stopper → one PI phase bus; 220k bias return | No internal connection; external socket wiring OPEN | Heater leg 2 | Chassis ground |
| OT1_OUT_B | Heater leg 1 | One TR3 primary end — phase group not yet assigned | Individual 470R screen resistor → B rail | Individual 1.5k stopper → one PI phase bus; 220k bias return | No internal connection; external socket wiring OPEN | Heater leg 2 | Chassis ground |
| OT1_OUT_C | Heater leg 1 | Other TR3 primary end — phase group not yet assigned | Individual 470R screen resistor → B rail | Individual 1.5k stopper → other PI phase bus; 220k bias return | No internal connection; external socket wiring OPEN | Heater leg 2 | Chassis ground |
| OT1_OUT_D | Heater leg 1 | Other TR3 primary end — phase group not yet assigned | Individual 470R screen resistor → B rail | Individual 1.5k stopper → other PI phase bus; 220k bias return | No internal connection; external socket wiring OPEN | Heater leg 2 | Chassis ground |

The A/B/C/D placeholders above are electrical placeholders only, not V7/V8/V9/V10 assignments. The two primary halves each serve two tubes. The actual four socket identities and pair membership remain OPEN pending a direct wire trace on the matching layout. Pin 1 is not assumed to be wired; record any external socket tie only if visible in the factory layout.

## 4. PI/output connections still requiring exact source closure

| Item | Established | Still OPEN |
|---|---|---|
| V6A grid | Pin 2; 1nF input coupling from common mixer | Exact 1M resistor endpoint and final junction |
| V6B grid | Pin 7; second PI grid-reference branch | Exact connection at the tail/reference junction |
| V6 plates | Pins 1 and 6; unequal 82k and 100k loads | Which physical pin uses which resistor; exact C-rail junctions |
| V6 cathodes | Pins 3 and 8 share LTP cathode network | Exact cathode join, 470R placement and 22k tail/NFB junction |
| PI outputs | Two 100nF capacitors, one per plate | Pin-to-capacitor assignment and phase-bus mapping |
| Output grids | Four pin-5 feeds, each with 1.5k stopper | Which two physical sockets belong to each phase |
| Output plates | Four pin-3 connections, two per primary half | Physical socket-to-TR3 primary terminal mapping and dot convention |
| NFB | 820R from secondary and 100R reference leg | Exact secondary terminal, polarity and tail injection node |
| Screens | Four pin-4 feeds through 470R resistors | Individual socket/resistor/rail endpoints |
| Bias | Two 220k phase-group return branches | Actual bias-pot wiper, split point and diode/filter polarity |

## 5. Heater and bias closure

- V1–V6: pins 4, 5 and 9 must be individually represented. The generic 6.3V convention (pins 4+5 tied as one side, pin 9 as the other) is a basing reference only; the actual factory winding routing and reference/ground must be confirmed socket by socket.
- V7–V10: heater pins 2 and 7 must each be traced to the two heater conductors.
- The factory layout shows paired green heater conductors and a separate pilot-lamp circuit. Exact winding terminal/reference topology is still OPEN.
- The fixed-bias circuit must remain explicit: transformer bias feed, 470R element, rectifier, 25uF filter, 10k-L control and 27k leg as recorded in R1.17. Do not replace it with an ideal -52V source.
- The exact bias diode polarity, filter-capacitor polarity, control lug/wiper and the two 220k branch junctions remain OPEN.

## 6. Immediate blockers before canonical netlist

1. Trace the matching layout socket-by-socket to identify V7–V10 physical order and pin-3 wires to each TR3 primary end.
2. Resolve the 82k/100k PI plate-load side assignment from the factory schematic and trace both coupling-capacitor paths to the two physical grid groups.
3. Resolve the exact V6 shared cathode/tail/NFB junction, both 1M grid returns and secondary NFB terminal/polarity.
4. Trace all V1–V10 heater pins to the actual TR1 heater winding and reference.
5. Close the bias rectifier/filter/control terminals and both phase-group bias returns.
6. Continue the complete jack, control, switch, tank and speaker-terminal endpoint ledger.
7. Only then freeze the canonical connected netlist and execute full-reference SPICE.

## 7. Acceptance state

- Generic socket basing V1–V10: **SOURCE-REFERENCE PASS**.
- Functional stage-to-socket assignment V1–V10: **SOURCE-TRACE PASS** at role level.
- PI and output component values/topology: **SOURCE-TRACE PASS** at block/value level.
- Physical V7–V10 primary-half pairing: **OPEN**.
- V6 exact plate/cathode/grid terminal map: **OPEN**.
- Complete heater socket/winding map: **OPEN**.
- Complete fixed-bias terminal map: **OPEN**.
- Complete connected factory netlist: **NOT ASSEMBLED**.
- Complete-reference SPICE validation: **NOT RUN**.

No operating-point, output-power, clipping, frequency-response or stability result is asserted by this increment.
