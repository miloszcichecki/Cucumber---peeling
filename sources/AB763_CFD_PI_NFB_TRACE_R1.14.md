# AB763 C-FD phase-inverter and NFB trace — R1.14

**Date:** 2026-12-02  
**Repository:** `miloszcichecki/Cucumber---peeling`, branch `main`  
**Primary source:** Fender Twin Reverb AB763 C-FD schematic  
https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763.pdf

This trace records the 12AT7 phase-inverter block and the global negative-feedback interface. It is a transcription increment, not a complete connected netlist or simulation result.

## 1. V6 phase-inverter identity and pin convention

The factory drawing identifies the phase inverter as a 12AT7. Use the standard 12AT7 dual-triode socket map:

| Pin | Function | V6A/V6B assignment |
|---:|---|---|
| 1 | Triode A plate | V6A plate |
| 2 | Triode A grid | V6A grid |
| 3 | Triode A cathode | V6A cathode |
| 6 | Triode B plate | V6B plate |
| 7 | Triode B grid | V6B grid |
| 8 | Triode B cathode | V6B cathode |
| 4, 5, 9 | Heater terminals | 6.3 V heater wiring; exact socket wiring remains to be mapped |

The physical PI socket is the first 12AT7 after the four 6L6GC sockets in the C-FD layout sequence. The project designator is V6. The other 12AT7 is the reverb driver V3; do not interchange them.

## 2. Factory PI values and signal topology

The C-FD schematic shows the following PI components and connections:

- V6 is a long-tail-pair 12AT7 phase inverter.
- V6A grid is driven from the summed preamp/mix output through a 0.001 µF coupling capacitor.
- Plate loads are asymmetric: **82 kΩ** and **100 kΩ**.
- The two cathode sections share the cathode/tail network.
- The cathode/tail network includes **470 Ω** and **22 kΩ** elements.
- The two PI outputs are AC-coupled to the two output-stage phase groups through **0.1 µF** coupling capacitors.
- Each output phase is then distributed to the two corresponding 6L6GC control grids through their individual **1.5 kΩ** grid stoppers.
- The PI grid-reference network uses **1 MΩ** resistors; exact lug-to-node endpoints must be retained from the C-FD drawing rather than replaced with arbitrary ground returns.

The 82 kΩ and 100 kΩ plate loads must not be swapped or averaged. Their asymmetry is part of the factory circuit.

## 3. Negative-feedback network

The factory drawing shows a global NFB return from the output-transformer secondary/speaker-output network into the V6 PI tail/reference network. The visible nominal elements are:

- **820 Ω** feedback resistor from the selected output-secondary node;
- **100 Ω** reference/return leg to ground;
- connection into the PI tail/cathode-reference network, not a separate op-amp-style summing node.

The correct secondary terminal, ground reference and dot polarity must be taken from the factory drawing. The output transformer secondary also feeds the internal speaker and external-speaker interface; the NFB source is therefore electrically coupled to the real speaker load.

## 4. Pin-to-net ledger — current closure

| Net/connection | Source-trace result | Closure |
|---|---|---|
| Summed preamp output → 0.001 µF → V6A grid (pin 2) | PI input path identified | Component endpoints to be checked |
| V6A plate (pin 1) → 82 kΩ → PI supply rail | Value and role identified | Rail endpoint open |
| V6B plate (pin 6) → 100 kΩ → PI supply rail | Value and role identified | Rail endpoint open |
| V6A cathode (pin 3) and V6B cathode (pin 8) | Shared tail topology identified | Exact junction/lug map open |
| Shared cathode/tail network | 470 Ω and 22 kΩ elements identified | Exact order and NFB junction endpoints open |
| V6A/V6B plate outputs → 0.1 µF coupling capacitors | Two phase paths identified | Phase-to-output-group assignment open |
| Each PI output → two 1.5 kΩ stoppers → four 6L6GC pin-5 grids | Factory grouping identified | Physical socket assignment open |
| NFB secondary tap → 820 Ω → PI tail/reference network | NFB path identified | Exact secondary terminal and polarity open |
| 100 Ω return leg | Value and ground reference shown | Exact junction open |
| PI grid-reference resistors | 1 MΩ elements identified | Both endpoints per resistor open |

## 5. Critical integration rules

1. Preserve the two unequal PI plate loads and both phase-specific coupling paths.
2. Keep the 0.001 µF PI input coupling capacitor separate from the 0.1 µF output coupling capacitors.
3. Do not ground the PI tail or grid-reference network by assumption; the factory NFB/bias reference topology must remain connected.
4. The NFB loop cannot be qualified with a generic 4 Ω resistor alone. The complete reference must use the frequency-dependent speaker-system model and the correct transformer secondary connection.
5. NFB polarity, gain margin, phase margin and peaking remain **NOT VALIDATED** until the full loop is assembled and a reproducible loop-break test is run.

## 6. Status

- V6 12AT7 PI identity and pin convention: **SOURCE-TRACE PASS**.
- 82 kΩ / 100 kΩ plate-load values: **SOURCE-TRACE PASS**.
- 470 Ω / 22 kΩ cathode-tail elements: **SOURCE-TRACE PASS**.
- 0.001 µF PI input and two 0.1 µF output coupling paths: **SOURCE-TRACE PASS**.
- 820 Ω NFB and 100 Ω return elements: **SOURCE-TRACE PASS**.
- Exact V6 socket lug endpoints, NFB tap polarity and V7–V10 phase assignment: **OPEN**.
- Integrated NFB stability: **NOT RUN**.
- Complete-reference SPICE validation: **NOT RUN**.

No closed-loop stability or performance claim is made by this trace.
