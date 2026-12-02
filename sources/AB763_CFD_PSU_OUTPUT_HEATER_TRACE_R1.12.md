# AB763 C-FD PSU, bias, heater and output-stage trace — R1.12

**Date:** 2026-12-02  
**Repository:** `miloszcichecki/Cucumber---peeling`, branch `main`  
**Primary electrical source:** Fender Twin Reverb AB763 C-FD schematic  
https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763.pdf  
**Physical wiring cross-check:** matching C-FD layout  
https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf

This is a source-image transcription increment. It is not a complete pin-to-net netlist and does not claim simulation validation. The schematic is authoritative for electrical connectivity; the layout is used only to corroborate physical wiring, wire colours and socket locations.

## 1. Source-image observations now captured

### 1.1 Main HT supply

| Item | C-FD drawing observation | Status |
|---|---|---|
| TR1 HT secondary | Two 340 VAC ends with a centre connection (340-0-340 VAC) | Source-visible |
| Rectifier | Two legs, three series diode symbols per leg (six total) | Source-visible |
| Standby | Switch is downstream of rectifier strings and upstream of the main reservoir/B+ feed | Source-visible |
| Reservoir | Two 70 µF / 350 V sections in series | Source-visible |
| Equalising resistors | Two 220 kΩ / 1 W resistors, each across one reservoir section | Source-visible |
| Output-stage supply | Reservoir feed rises to the output-transformer primary centre-tap / plate-supply node | Source-visible |
| Downstream filtering | Three distinct 20 µF / 525 V sections associated with B/C/D supply regions | Source-visible |
| Voltage annotations | Approximately +460 V, +458 V and +410 V appear at the indicated supply regions | Source-visible; not yet assigned to every tube pin |

**Important:** the 70 µF series pair is the reservoir. The three 20 µF / 525 V sections are downstream filter sections, not additional 70 µF reservoir capacitors.

### 1.2 What is deliberately still unresolved in the HT net map

The low-resolution source image is sufficient to identify topology and values, but not to freeze every diode terminal and wire junction. The following must remain explicit open endpoints until a higher-resolution source or a carefully enlarged drawing trace confirms them:

- individual diode reference designators, exact diode type and anode/cathode endpoints;
- exact HT winding terminal-to-diode mapping and centre-tap connection;
- standby switch pole/throw mapping and exact switched node;
- which physical terminal of each 70 µF capacitor connects to the series midpoint, balancing resistor and outer rails;
- exact endpoints of each 20 µF section and each associated dropper/choke;
- full A/B/C/D rail assignment to every plate, screen and preamp supply node.

No diode polarity or rail assignment is guessed from the visual count alone.

### 1.3 Fixed-bias supply

The schematic and matching layout show a separate negative-bias supply path, a nominal −52 V annotation, a 10 kΩ-L bias adjustment control and two 220 kΩ output-grid return branches in the output-stage area.

The layout also visibly identifies the bias/control wiring separately from the green 6.3 V heater wiring. The bias network is part of the factory reference and must not be replaced by a fixed ideal voltage source.

**Open before netlist freeze:**
- exact TR1 bias-winding terminals and their relation to the HT winding;
- rectifier diode type/polarity and exact filter-capacitor terminals;
- 10 kΩ-L control lug-to-wiper mapping and adjustment range;
- exact split/branch points of the negative-bias feed;
- whether each 220 kΩ element serves one output tube or a paired grid branch at the exact schematic junction;
- exact connection of all four 6L6GC control-grid pins, coupling capacitors and grid-stopper resistors.

The −52 V label is a source annotation, not a claim that the bias bus remains at −52 V under load or adjustment.

### 1.4 Output stage and output transformer

The C-FD drawing identifies a four-tube 6L6GC output stage and factory output transformer TR3 **125A29A**. The output stage is push-pull and the transformer primary centre tap is supplied from the main reservoir/plate rail. The drawing shows individual screen-feed resistors and individual control-grid stopper paths at the output tubes.

The source image supports recording the visible resistor values in the component register, but the terminal-by-terminal association of each resistor with each physical socket pin is not yet frozen. Do not assign V7/V8 to one primary half and V9/V10 to the other solely from left-to-right socket order.

**Still open:**
- V7–V10 socket-to-schematic identity and pin numbering;
- exact plate-pin-to-primary-end mapping for all four tubes;
- exact screen-pin, screen-resistor and B+ rail endpoints;
- exact control-grid pin, stopper, coupling-capacitor and bias-return endpoints;
- output-transformer primary winding polarity/dot convention and secondary grounding/NFB takeoff;
- winding resistance, turns ratio, leakage, magnetising inductance and saturation model provenance.

### 1.5 Heater and pilot-lamp system

The schematic labels the heater supply as **6.3 V** and explicitly routes it to all 6.3 V heaters and the pilot light. The matching layout shows the paired green heater conductors and the pilot-light wiring, with heater wiring distributed across the tube sockets.

This confirms the heater subsystem belongs in the complete reference; it is not an incidental auxiliary connection.

**Still open:** exact heater-winding terminals/centre reference, whether the reference is a real centre tap or a layout-grounded/artificial reference, pilot-lamp terminal mapping, and the pin-4/5/9 (12AX7/7025) or pin-4/5/9 (12AT7) heater connection mode at each socket. Every socket must be transcribed individually; do not infer a universal heater pin connection from tube type alone.

## 2. Layout cross-check

The C-FD layout shows:
- four 6L6GC sockets grouped at the output end;
- the subsequent small-signal socket sequence 12AT7, 12AX7, 7025, 12AT7, 7025, 7025;
- paired green heater conductors routed from the pilot-light/heater area to the tube sockets;
- separate standby and ground switches in the mains/control area;
- separate speaker and external-speaker jacks.

Physical order is not a substitute for electrical tube designator or push-pull phase assignment. The existing project convention remains V1 Normal, V2 Vibrato, V3 reverb driver, V4 reverb recovery/dry mix, V5 tremolo oscillator, V6 PI and V7–V10 output quartet, subject to complete socket-electrode verification.

## 3. Engineering decisions for the next netlist pass

1. Preserve TR1, TR2 choke and TR3 125A29A as distinct factory components. Do not silently substitute Hammond models.
2. Model the negative bias supply as a circuit with rectification, filtering, adjustment and branch loading, not as an ideal −52 V source.
3. Model the heater supply and its reference/grounding explicitly. Heater wiring is not to be omitted from the complete factory reference.
4. Preserve all four output tubes and individual grid/screen networks.
5. Keep every unresolved terminal marked OPEN in the connectivity register; do not close a net by visual proximity.
6. Only generate the canonical connected netlist after the open pin-to-net endpoints have been resolved against the source.

## 4. Validation status

- Main HT topology/value transcription: **PARTIAL PASS** (topology and major values visually confirmed; terminal mapping open).
- Fixed-bias topology: **PARTIAL PASS** (negative supply, −52 V annotation, 10 kΩ-L adjustment and 220 kΩ branches observed; exact connectivity open).
- Heater supply: **PARTIAL PASS** (6.3 V supply and pilot-light distribution observed; socket pin/reference mapping open).
- Four-6L6GC output stage / TR3 identity: **PARTIAL PASS** (tube count and factory transformer identity confirmed; individual tube/primary mapping open).
- Complete pin-to-pin netlist: **NOT COMPLETE**.
- Complete-reference SPICE validation: **NOT RUN**.

No operating-point, rated-power, clipping or stability claim is made by this document.
