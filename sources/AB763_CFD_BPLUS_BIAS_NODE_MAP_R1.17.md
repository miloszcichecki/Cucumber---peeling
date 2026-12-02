# AB763 C-FD B+ and fixed-bias node map — R1.17

**Date:** 2026-12-02  
**Repository:** `miloszcichecki/Cucumber---peeling`, branch `main`  
**Primary electrical source:** C-FD AB763 schematic image  
https://schematicheaven.net/fenderamps/twin_reverb_ab763_schem.pdf  
**Primary physical cross-check:** C-FD AB763 layout image  
https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf  
**Independent secondary cross-check:** Circuit Codex AB763 Twin reference, verified 2026-08-08 (its own DC model, not this project's validation)  
https://circuitcodex.com/amps/ab763-twin/

## 1. Corrected high-voltage supply chain

The factory schematic and the independent source cross-check support the following B+ progression. The factory boxed letters are retained literally.

| Factory node / region | Nominal printed voltage | Connectivity / load role | Confidence |
|---|---:|---|---|
| Reservoir / TR3 primary CT rail | +460 V | Reservoir pair after standby; feeds output-transformer primary centre tap and 6L6GC plates | Factory schematic visible |
| B | +458 V | TR2 choke output; 6L6GC screen feeds and high-voltage loads including reverb-driver/tremolo supply | Factory schematic + secondary cross-check |
| C | +450 V | B through 1 kΩ / 1 W dropper; V6 PI plate-load supply | Factory schematic + secondary cross-check |
| D | +410 V | C through 4.7 kΩ / 1 W dropper; six 100 kΩ preamp plate-load supply groups | Factory schematic + secondary cross-check |

The three 20 µF / 525 V filter sections are associated with factory nodes B, C and D respectively. The two 70 µF / 350 V series cans remain the main reservoir and are not part of this B/C/D trio.

**Topology summary:**  
`TR1 340-0-340 VAC → six-diode silicon full-wave rectifier → standby → 70 µF + 70 µF series reservoir (with 220 kΩ / 1 W balancing resistors) → +460 V / TR3 CT → TR2 choke → B (+458 V) → 1 kΩ / 1 W → C (+450 V) → 4.7 kΩ / 1 W → D (+410 V)`.

This is a node-level topology transcription. The exact choke winding resistance/inductance, cap ESR, transformer source impedance and loaded voltages still need model data and operating-point validation.

### 1.1 Important naming correction

Factory schematic labels:
- A = shared cathode node for Normal/Vibrato second stages;
- E = shared cathode node for reverb-recovery/mix-driver stages;
- B/C/D = B+ filter nodes.

Never call the factory cathode node A “B+1”. That convention belongs to later redrawn board documentation, not the C-FD source.

## 2. Fixed-bias supply map

The C-FD layout visibly confirms:
- a dedicated bias supply section;
- a **470 Ω / 1 W** series resistor;
- a rectifier diode;
- a filter capacitor in the bias section;
- a **10K-L** bias adjustment control;
- a negative output conductor marked **−52 V**.

The independent secondary reconstruction gives the bias network as a transformer bias tap feeding the 470 Ω / 1 W resistor, rectifier and 25 µF / 50 V filter, followed by a 10 kΩ linear balance control and 27 kΩ leg. This secondary detail is a useful candidate trace, but exact diode polarity, winding terminal, filter polarity and pot lug endpoints must still be confirmed directly against a legible factory image before the netlist is frozen.

The negative-bias bus feeds two phase-group grid-return branches:
- one 220 kΩ grid-leak branch for the two tubes driven by one PI phase;
- one 220 kΩ grid-leak branch for the two tubes driven by the opposite PI phase;
- each output tube also has its own 1.5 kΩ grid stopper.

Do not model the grid return as four independent 220 kΩ resistors; the factory topology is two phase-group 220 kΩ branches feeding two output grids each, with individual grid stoppers.

## 3. Screen and plate supply distinctions

- 6L6GC plates connect to the two ends of the TR3 primary, whose centre tap is on the +460 V reservoir rail.
- 6L6GC screens are individually fed through 470 Ω / 1 W resistors from node B (+458 V).
- The choke is between the reservoir/OT-CT rail and node B, not between the 1 kΩ and 4.7 kΩ preamp droppers.
- PI plate loads are supplied from node C (+450 V).
- The six preamp 100 kΩ plate loads are supplied from node D (+410 V).

This separates the four supply functions that must not be collapsed into one ideal B+ source.

## 4. Tube-stage supply allocation to preserve

| Stage | Supply region | Notes |
|---|---|---|
| V1 Normal 7025 | D / +410 V | Two 100 kΩ plate-load stages |
| V2 Vibrato 7025 | D / +410 V | Two 100 kΩ plate-load stages |
| V3 reverb-driver 12AT7 | B / +458 V | Both triodes paralleled; transformer primary in plate path |
| V4 reverb recovery + dry mix-driver 7025 | D / +410 V | Two 100 kΩ plate-load stages |
| V5 tremolo 12AX7 | B / +458 V | Oscillator/driver supply, not the preamp D rail |
| V6 PI 12AT7 | C / +450 V | 82 kΩ and 100 kΩ plate loads |

The above stage-to-rail allocation is corroborated by the independent secondary reconstruction and the C-FD voltage labels; the exact physical wire endpoints still need to be recorded per component.

## 5. Required next SPICE implementation

Use separate named nodes, not a single ideal rail:
- `BPLUS_RESERVOIR_460`
- `BPLUS_B_458`
- `BPLUS_C_450`
- `BPLUS_D_410`
- `BIAS_NEG_ADJ`
- `BIAS_GRID_GROUP_A`
- `BIAS_GRID_GROUP_B`

Represent TR2 with a documented choke model and D/C dropper resistors with vintage tolerance. Keep the two 70 µF reservoir sections and three 20 µF downstream capacitors separate, with their balancing resistors. The fixed-bias circuit must include its rectifier, filter and adjustment network; a fixed ideal −52 V source is only a temporary diagnostic boundary condition, never the canonical supply model.

## 6. Status

- +460 V reservoir / output-transformer CT role: **SOURCE-TRACE PASS**.
- TR2 choke to B (+458 V) screen/high-voltage rail: **SOURCE-TRACE PASS**.
- B → 1 kΩ / 1 W → C (+450 V) PI rail: **SOURCE-TRACE PASS**.
- C → 4.7 kΩ / 1 W → D (+410 V) preamp plate rail: **SOURCE-TRACE PASS**.
- 20 µF / 525 V B/C/D filter allocation: **SOURCE-TRACE PASS** at node level.
- Fixed-bias 470 Ω / 1 W, rectifier, filter, 10K-L and −52 V topology: **PARTIAL PASS**; terminal/polarity/lug mapping open.
- Full PSU/bias transient model and operating point: **NOT RUN**.
