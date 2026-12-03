> **SUPERSEDED FOR INPUT JACK 2 NORMAL CONTACT BY R1.42.** The previous statement that every unplugged jack's NORMAL contact grounds its own TIP is incorrect for Input 2. Input 1 NORMAL grounds TIP1 when unplugged; Input 2 NORMAL connects TIP2 to TIP1 when unplugged. See `sources/AB763_CFD_INPUT_JACK_NORMAL_CONTACT_CORRECTION_R1.42.md` and the R0.7 integrated decks.

# AB763 C-FD functional jack-terminal ledger — R1.33

**Date:** 2026-12-02  
**Branch:** `main`  
**Primary authority:** Fender AB763 C-FD schematic and matching C-FD chassis layout  
**Supersedes:** the unnecessary physical-lug OPEN wording in R1.27; it does not invent a manufacturer-specific lug numbering scheme.

## 1. Terminal vocabulary for the canonical circuit

Use functional electrical terminals only:
- `TIP`: signal / switched control contact;
- `SLEEVE`: signal return or chassis reference, exactly as shown by the factory circuit;
- `NORMAL`: jack's internal spring contact, only on a factory symbol that shows a switched/normalled contact.

Do not create a `RING` terminal unless the source actually shows a TRS jack. Do not model physical lug numbers such as 1/2/3. The canonical netlist needs the electrical contacts and their states, not the manufacturer's mechanical numbering.

For a switched mono jack, `NORMAL` is a distinct contact that is connected to TIP when no plug is inserted and opens when a plug is inserted, unless the factory symbol explicitly shows another arrangement. This is a functional contact definition, not a physical lug assignment.

## 2. Four instrument input jacks

The factory schematic shows two input jacks per channel and their normalled switching network. Each jack is represented with TIP, SLEEVE and NORMAL.

| Jack | TIP connection | SLEEVE | NORMAL, plug absent | NORMAL, plug inserted |
|---|---|---|---|---|
| Normal Input 1 | Own 68 kΩ grid-feed branch; 1 MΩ leak is on the jack side of the 68 kΩ resistor | Ground return | Grounds its own TIP node | Open |
| Normal Input 2 | Own 68 kΩ grid-feed branch | Ground return | Grounds its own TIP node | Open |
| Vibrato Input 1 | Own 68 kΩ grid-feed branch; 1 MΩ leak is on the jack side of the 68 kΩ resistor | Ground return | Grounds its own TIP node | Open |
| Vibrato Input 2 | Own 68 kΩ grid-feed branch | Ground return | Grounds its own TIP node | Open |

This preserves the factory two-input loading behaviour. The jack's NORMAL contact is not an extra resistor and is not a permanent TIP-to-ground short: it is conditional on plug insertion.

## 3. Pedal jacks

| Jack | TIP | SLEEVE | External switch state |
|---|---|---|---|
| Vibrato pedal | Oscillator footswitch-control node | Ground/reference return | Pedal CLOSED (TIP-to-SLEEVE) grounds the control node and enables oscillation; OPEN allows the 2.2 MΩ path to stop the oscillator |
| Reverb pedal | Reverb-return mute/shunt control node | Reverb signal return/ground reference | Pedal CLOSED shunts the reverb return and mutes wet return; OPEN leaves the reverb return available |

The pedal's external footswitch is represented as a separate switch between TIP and SLEEVE. Do not confuse that external switch with the jack's internal NORMAL spring contact. The factory layout names the two pedal jacks separately.

## 4. Reverb tank jacks

| Jack | TIP | SLEEVE | NORMAL |
|---|---|---|---|
| Reverb INPUT | TR4 125A20B secondary signal to tank input | Tank signal return | None shown on factory drawing |
| Reverb OUTPUT | Tank output signal to V4A recovery input network | Tank signal return | None shown on factory drawing |

Keep the tank send and return as separate connectors and separate dynamic tank ports. Do not short them together or replace the tank with a resistor pair.

## 5. Speaker jacks

| Jack | TIP | SLEEVE | NORMAL |
|---|---|---|---|
| SPKR | TR3 125A29A secondary hot | TR3 secondary return / grounded return as shown | No separate normalled function required by the electrical netlist from the C-FD symbol |
| EXT SPKR | Same TR3 secondary hot node as SPKR | Same secondary return | No separate normalled function required by the electrical netlist from the C-FD symbol |

The two speaker connectors belong to the same output-secondary network. The connected speaker/cabinet load must represent the factory two-speaker system and the external-speaker connection, not two unrelated amplifier outputs. Do not invent a switching contact where the C-FD drawing does not require one.

## 6. Netlist representation

Use explicit contact subcircuits or switches:
- Input jacks: TIP, SLEEVE, NORMAL, with NORMAL-to-TIP closed only in the unplugged state.
- Pedal jacks: TIP and SLEEVE plus a separate external footswitch switch.
- Tank jacks: TIP and SLEEVE, no normalled contact unless later primary evidence shows one.
- Speaker jacks: TIP and SLEEVE on the shared secondary nodes.

Physical manufacturer lug numbering, jack brand and jack model are intentionally outside the electrical netlist. They are PCB/chassis procurement details and can be selected later without changing the circuit's functional terminal map.

## 7. Evidence boundaries

- Factory jack inventory and jack locations: C-FD schematic/layout.
- Four input-jack normalled behaviour: C-FD input symbols and corroborating AB763 circuit explanation.
- Vibrato pedal CLOSED-to-ground enables oscillator: C-FD oscillator switch node and 2.2 MΩ stop path, cross-checked against the independent AB763 analysis.
- Reverb pedal mute function: C-FD reverb-return shunt path.
- Tank and speaker connector roles: C-FD schematic/layout.
- No manufacturer-specific lug numbers are required or claimed.

## 8. Source drawings and cross-check

- Factory AB763 C-FD schematic: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763.pdf
- Matching factory AB763 C-FD layout: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf
- Independent functional cross-check for the input-jack and vibrato footswitch states: https://bench.swellamps.com/preamp-reverb-twin-1963/
