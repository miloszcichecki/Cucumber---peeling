# AB763 PI terminal-map reconciliation and R1.22 erratum — R1.23

**Date:** 2026-12-02  
**Branch:** `main`  
**Factory authority:** Fender Twin Reverb AB763 C-FD schematic and matching C-FD layout  
**Independent detailed cross-check:** Circuit Codex AB763 Twin, archive revision `8b3d43e73560aedcdfb3f46e6bb84c4e42d71741`, including its `amps/ab763-twin/layout.yaml`, `netlist.cir` and `sch_map.yaml`.

This increment reconciles detailed terminal claims from an independent, source-derived reconstruction against the project's still-open factory endpoint ledger. It does not silently promote a secondary reconstruction into direct factory evidence.

## 1. Erratum to R1.22: physical output socket order

R1.22 stated the left-to-right physical order as V10, V9, V8, V7. That statement is **withdrawn**: the factory C-FD layout labels the four positions by tube type (6L6GC) and does not print V7–V10 designators at those sockets. The independent Circuit Codex redraw assigns V7, V8, V9, V10 from left to right, while other later redraw conventions can number the row in the opposite direction.

Therefore:
- factory physical fact: four adjacent 6L6GC sockets precede the V6 PI socket;
- cross-source functional pair fact: V7/V8 are one phase group and V9/V10 the other;
- exact factory physical-position-to-designator mapping: **OPEN** until the original drawing's orientation/designator convention is independently established.

The V7/V8 and V9/V10 phase-group membership remains cross-source corroborated. Only R1.22's claimed left-to-right designator order is withdrawn.

## 2. Detailed V6 terminal candidate from the independent layout reconstruction

The independent source-derived layout map gives the following explicit socket-pin relationships:

| V6 terminal | Candidate connection | Evidence status |
|---|---|---|
| Pin 6 (triode B plate) | 82 kΩ hot plate-load branch; 0.1 µF output coupler to V7/V8 grid bus | Cross-source corroborated; direct factory endpoint recheck pending |
| Pin 1 (triode A plate) | 100 kΩ cold plate-load branch; 0.1 µF output coupler to V9/V10 grid bus | Cross-source corroborated; direct factory endpoint recheck pending |
| Pin 7 (triode B grid) | Main 0.001 µF mixer input; 1 MΩ hot-grid return to tail junction | Cross-source corroborated; direct factory endpoint recheck pending |
| Pin 2 (triode A grid) | 1 MΩ cold-grid return to tail junction; additional 0.1 µF feedback-coupling branch from NFB node | Cross-source corroborated; direct factory endpoint recheck pending |
| Pins 3 and 8 (cathodes) | Joined cathode node above 470 Ω tail resistor | Cross-source corroborated |
| Heater pins 4/5/9 | Not resolved by this increment | OPEN |

This corrects the ambiguity in the earlier generic A/B pin labels: in this source-derived mapping, **the 82 kΩ hot side is V6 pin 6, not pin 1**, and the 100 kΩ cold side is V6 pin 1, not pin 6.

## 3. PI/NFB junction candidate

The independent layout and DC netlist describe this connected topology:

1. V6 pins 3 and 8 join at the cathode node.
2. A 470 Ω resistor connects the joined cathodes to the tail junction JPI.
3. Both 1 MΩ grid-return resistors terminate at JPI:
   - hot grid pin 7 → 1 MΩ → JPI;
   - cold grid pin 2 → 1 MΩ → JPI.
4. A 22 kΩ resistor connects JPI to the NFB node.
5. The 820 Ω NFB resistor connects the selected OT secondary/speaker node to the NFB node.
6. A 100 Ω resistor connects the NFB node to ground.
7. A further 0.1 µF capacitor couples the NFB node to V6 cold grid pin 2 in the independent layout reconstruction.

The 0.1 µF feedback-to-cold-grid capacitor is distinct from the two 0.1 µF PI plate-to-output-grid coupling capacitors. Earlier R1.14/R1.21 summaries only listed the two output couplers; the feedback-coupling capacitor must also be carried in the terminal ledger and verified against the factory C-FD schematic before the canonical netlist is frozen.

The 820 Ω source terminal and absolute polarity remain OPEN. Do not select the OT secondary terminal or infer positive feedback/negative feedback from the secondary pin labels alone.

## 4. Output phase mapping candidate

The independent reconstruction's detailed wiring assigns:
- V6 pin 6 / 82 kΩ hot plate / 0.1 µF output coupler → V7 and V8 grid bus;
- V6 pin 1 / 100 kΩ cold plate / 0.1 µF output coupler → V9 and V10 grid bus.

Each phase bus has one 220 kΩ bias-return branch and two individual 1.5 kΩ grid stoppers. Each output tube retains its own 470 Ω / 1 W screen resistor.

The two physical pair memberships are retained as corroborated. Exact primary winding polarity/dot convention remains OPEN.

## 5. Heater caution

The independent layout reconstruction describes a daisy-chain heater route, but its declared 12A*7/7025 socket connections do not, by themselves, establish the standard 6.3 V pin-4/pin-5 tie and pin-9 opposite-leg relationship for every noval socket. Its own verification page reports heater/filament supply-leg connections as not established.

Consequently, do not copy that chain into the canonical netlist as a closed heater circuit. The factory sheet's "TO ALL 6.3 VOLT HEATERS" annotation confirms the distribution function, but the complete pin-4/pin-5/pin-9 and winding-reference topology remains OPEN pending a direct factory-source terminal trace.

## 6. Required direct factory verification before netlist freeze

1. Confirm V6 pin 6/82 kΩ hot and pin 1/100 kΩ cold against the original C-FD schematic's tube pin labels.
2. Confirm main mixer 0.001 µF enters V6 pin 7.
3. Confirm the extra 0.1 µF feedback coupling from NFB node to V6 pin 2.
4. Confirm both 1 MΩ grid returns meet JPI, the joined cathodes connect through 470 Ω to JPI, and 22 kΩ joins JPI to NFB.
5. Confirm the 820 Ω source is the intended OT secondary terminal and determine its phase relative to the primary.
6. Resolve V7–V10 physical socket numbering and heater pin routing from factory evidence.

## 7. Acceptance state

- V7/V8 and V9/V10 phase-group membership: **CROSS-SOURCE CORROBORATED**.
- R1.22 physical left-to-right V10/V9/V8/V7 order: **WITHDRAWN**.
- V6 pin-6 hot/82 kΩ and pin-1 cold/100 kΩ assignment: **CROSS-SOURCE CORROBORATED; FACTORY RECHECK REQUIRED**.
- V6 pin-7 main input and pin-2 feedback/grid-return assignment: **CROSS-SOURCE CORROBORATED; FACTORY RECHECK REQUIRED**.
- Extra 0.1 µF NFB-node-to-cold-grid branch: **CROSS-SOURCE CORROBORATED; FACTORY RECHECK REQUIRED**.
- Exact NFB secondary terminal and absolute polarity: **OPEN**.
- Heater pin/winding/reference map: **OPEN**.
- Bias terminal map: **OPEN**.
- Complete connected factory netlist: **NOT ASSEMBLED**.
- Full-reference SPICE validation: **NOT RUN**.
