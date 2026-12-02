# AB763 C-FD four-6L6 output-stage trace — R1.13

**Date:** 2026-12-02  
**Repository:** `miloszcichecki/Cucumber---peeling`, branch `main`  
**Electrical authority:** Fender Twin Reverb AB763 C-FD schematic  
https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763.pdf  
**Physical cross-check:** matching C-FD layout  
https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf

## 1. Output-stage topology transcribed from the factory drawing

The factory schematic explicitly draws four 6L6GC output sections as two parallel push-pull groups:

- two output-tube plate connections share one end of the TR3 primary;
- two output-tube plate connections share the other end of the TR3 primary;
- the TR3 primary centre tap is connected to the main high-voltage supply;
- the four screen feeds are individually resistor-fed from the screen supply;
- the four control-grid feeds are individually stopper-fed from the two phase-inverter coupling branches;
- the negative fixed-bias network returns the control-grid branches through two 220 kΩ grid-return elements;
- all four cathodes return to chassis ground;
- TR3 is factory part **125A29A**.

This grouping is visible in the electrical drawing. It does not by itself establish the physical socket-to-primary-half mapping on the chassis layout.

## 2. Individual output-tube electrode map

Use the standard 6L6GC octal electrode numbering as the socket-level reference:

| Pin | Electrode | Factory-reference connection to capture |
|---:|---|---|
| 2 | Heater | 6.3 V heater winding |
| 3 | Plate | One of the two TR3 primary ends; paired two tubes per end |
| 4 | Screen grid | Individual 470 Ω / 1 W screen resistor, then screen B+ rail |
| 5 | Control grid | Individual 1.5 kΩ grid stopper, driven from one PI coupling-capacitor branch; DC return through the associated 220 kΩ negative-bias branch |
| 7 | Heater | 6.3 V heater winding |
| 8 | Cathode / beam-forming connection | Chassis ground |
| 1, 6 | No internal electrode connection on a standard 6L6GC | Socket wiring must still be checked for external tie/unused lug; do not assume a lug is wired |

The pin/electrode convention is a tube-base reference. The actual factory socket-lug wiring and wire routing still need to be recorded per physical socket.

## 3. Factory component values visible at the output stage

- Four individual screen resistors: **470 Ω / 1 W**.
- Four individual control-grid stopper resistors: **1.5 kΩ**.
- Two phase-inverter coupling branches: **0.1 µF** coupling capacitors are shown feeding the two output-grid groups.
- Two negative-bias grid-return branches: **220 kΩ** each.
- Four 6L6GC output tubes.
- Factory output transformer TR3: **125A29A**.
- Factory speaker interface: internal speaker system plus external speaker jack, total nominal load **4 Ω**.

These are the values visible in the C-FD schematic/layout pair. They are not yet a complete per-socket BOM mapping because the physical V7–V10 socket identity and all socket-lug endpoints have not been closed.

## 4. Pairing and designator discipline

The drawing establishes two electrically distinct push-pull plate groups, each containing two parallel 6L6GC sections. It is not safe to map those groups onto V7/V8 versus V9/V10 by assuming that left-to-right physical order equals schematic top-to-bottom order.

Required before freezing:
1. identify each of the four physical output sockets in the layout;
2. follow its pin-3 plate wire to the corresponding TR3 primary end;
3. follow its pin-4 screen resistor to the screen rail;
4. follow its pin-5 stopper and associated coupling-capacitor/bias-return junction;
5. record pin-2/pin-7 heater wiring and pin-8 chassis return;
6. label the two primary halves with an explicit dot/polarity convention.

Until then, keep socket identifiers as physical placeholders `OT1_OUT_A` through `OT1_OUT_D` and keep the two primary groups as `OT_PRI_END_1` and `OT_PRI_END_2`. Do not assign the final V7–V10 mapping.

## 5. NFB and transformer boundary

TR3 secondary wiring feeds the internal and external speaker connections. The factory 4 Ω load condition is the nominal system interface, but the complete reference uses the frequency-dependent two-speaker cabinet model rather than a fixed resistor as its final load.

The NFB takeoff must be taken from the exact secondary terminal shown by the factory drawing and returned to the V6 phase-inverter network with the correct polarity. Do not select a secondary tap or transformer dot convention by assumption. The TR3 primary/secondary winding model remains a separate modelling task; the part number alone does not provide winding resistance, leakage inductance, magnetising inductance or saturation data.

## 6. Status

- Four-6L6GC push-pull topology: **SOURCE-TRACE PASS**.
- Two parallel tubes per primary half: **SOURCE-TRACE PASS**.
- Individual 470 Ω / 1 W screen feed and 1.5 kΩ grid stopper values: **SOURCE-TRACE PASS**.
- Two 220 kΩ negative-bias grid-return branches: **SOURCE-TRACE PASS**.
- TR3 125A29A identity: **SOURCE-TRACE PASS**.
- Physical V7–V10 socket mapping to primary halves: **OPEN**.
- Exact socket-lug wiring and transformer winding polarity: **OPEN**.
- Complete output-stage SPICE model and validation: **NOT RUN**.

No rated-output, clipping, distortion, operating-point or stability result is asserted by this transcription.
