# AB763 C-FD visual source-trace addendum — R1.11

**Date:** 2026-12-02  
**Repository:** `miloszcichecki/Cucumber---peeling`, branch `main`  
**Purpose:** record direct visual checks against the factory C-FD schematic and matching C-FD layout. This is a source-trace addendum, not a frozen netlist or a simulation result.

## Governing primary drawings inspected

1. Fender Twin Reverb AB763 C-FD schematic:  
   https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763.pdf
2. Matching Fender Twin Reverb AB763 C-FD layout:  
   https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf

The schematic is the electrical authority. The layout is used for physical socket, control, wiring and transformer context; it does not replace pin-to-net tracing.

## Visual confirmations from the factory schematic

### HT rectifier and reservoir

The C-FD drawing visibly shows:

- TR1 HT secondary marked 340 VAC – 0 – 340 VAC.
- Two rectifier legs, each drawn as a string of three silicon diodes (six diode symbols total).
- Standby switching downstream of the rectifier network and upstream of the reservoir/B+ distribution.
- Two 70 µF / 350 V reservoir capacitors in series.
- Two 220 kΩ / 1 W balancing resistors, one across each reservoir capacitor.
- The reservoir node feeds the output-transformer primary centre-tap / output-stage plate supply.
- Downstream filtering is drawn as three separate 20 µF / 525 V sections associated with the B/C/D supply nodes; the schematic voltage annotations include approximately +460 V, +458 V and +410 V at the relevant supply regions.

**Correction to preserve:** do not interpret the three downstream 20 µF filter sections as three 70 µF reservoir capacitors. The reservoir is the pair of 70 µF / 350 V capacitors in series. The 20 µF / 525 V sections are downstream filter elements. This agrees with the direct C-FD drawing view and supersedes the earlier ambiguous text-extraction note.

The exact diode part type, each diode's electrical polarity/node endpoint, standby switch terminal mapping, and each filter capacitor's precise node assignment still require explicit pin-to-net transcription from the drawing; the visual count alone is not a frozen netlist.

### Output transformer and speaker system

- The schematic identifies TR3 as 125A29A.
- The output is shown feeding the internal speaker system and external speaker connection.
- The factory drawing indicates a total 4 Ω speaker load.
- The layout also shows the speaker and external-speaker jack wiring.

Keep TR3 125A29A as the factory identity. A Hammond 1750W or other replacement candidate must remain a separately labelled substitute, not be renamed as the factory transformer.

### Physical tube order on the matching layout

Reading the tube sockets left-to-right along the lower edge of the C-FD layout, the visible sequence is:

1. Four 6L6GC output sockets.
2. 12AT7.
3. 12AX7.
4. 7025.
5. 12AT7.
6. 7025.
7. 7025.

This is a physical layout observation. The role/designator association must be cross-referenced with the electrical schematic and existing tube register before assigning pin nets. The working designator convention already recorded in the project is V1 = Normal, V2 = Vibrato, V3 = reverb driver, V4 = shared reverb-recovery/dry-mix 7025, V5 = tremolo oscillator, V6 = phase inverter, V7–V10 = output quartet. Treat that association as provisional until every socket electrode is traced to the schematic.

## Register reconciliation required

The current component transcription register and older dry-path map were created under a narrower historical scope. They must not be treated as the canonical complete reference. In particular:

- Existing entries labelled V1A/V1B as Vibrato are stale under the current designator convention; Vibrato is V2A/V2B and Normal is V1A/V1B.
- The current canonical scope includes both Normal and Vibrato channels, complete spring reverb and tank interface, optical tremolo, original PSU, PI, four output tubes, OT, NFB and frequency-dependent speaker load.
- The [A] cathode node is shared between the Normal and Vibrato second stages.
- The [E] cathode node is shared between the reverb recovery and dry mix-driver triodes.
- The 500 pF reverb-send branch and 470 kΩ reverb-return feed are distinct electrical branches and must both be traced.
- The 50 kΩ-RA Intensity control and optocoupler/LDR network must remain in the full factory reference.

Do not “fix” stale records by simply renaming a whole channel or deleting effects. Add the complete factory connections and retain source provenance for each endpoint.

## Next pin-to-net work — mandatory order

1. Trace TR1 HT secondary → rectifier strings → standby → reservoir capacitors/balancers → A/B/C/D rails, including every diode polarity and capacitor endpoint.
2. Trace the fixed-bias supply from its transformer winding/rectification through adjustment/balance network to both 220 kΩ output-grid return branches; capture all four individual 6L6GC control-grid stopper and screen-resistor endpoints.
3. Trace TR2 choke and every B/C/D filter/dropper branch, then heater winding, pilot lamp and all tube heater pins/ground reference.
4. Trace V6 12AT7 PI physical pins, 82 kΩ/100 kΩ plate loads, 470 Ω cathode link, 22 kΩ tail, grid returns, coupling capacitors and the NFB return junction.
5. Trace V7–V10 socket pin assignments and the two OT primary ends/centre tap; do not infer push-pull pairing from physical left/right order alone.
6. Trace the full reverb and tremolo networks and their shared-node interfaces before assembling the canonical complete netlist.

## Validation status

- Factory drawing visual inspection: **PASS — source image inspected** for the confirmations above.
- Complete pin-to-pin transcription: **NOT COMPLETE**.
- Complete connected SPICE netlist: **NOT ASSEMBLED**.
- Full-reference ngspice validation: **NOT RUN**.
- Any old reduced deck or historical result: diagnostic/legacy evidence only; not acceptance evidence for the complete reference.

No operating-point or performance claim is made by this source-trace note.
