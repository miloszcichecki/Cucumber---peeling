# AB763 C-FD socket-pin ledger: V3–V6 — R1.32

**Date:** 2026-12-02  
**Branch:** `main`  
**Primary authority:** Fender Twin Reverb AB763 C-FD schematic and matching C-FD layout  
**Supplementary authority:** standard manufacturer basing data for 12AT7, 12AX7 and 7025 noval dual triodes

## 1. Source hierarchy and method

The factory schematic is authoritative for electrical topology and component connections. The matching factory layout is authoritative for physical socket locations, lead routing and the association of the drawn circuit with the chassis socket row. Standard tube basing data supplies the numbered electrode functions where the factory drawing identifies the valve type but does not print every socket-pin number beside every connection.

The C-FD layout's physical sequence, read left-to-right after the four 6L6GC output sockets, is: 12AT7, 12AX7, 7025, 12AT7, 7025, 7025. The circuit-function assignment is V6 PI (12AT7), V5 tremolo (12AX7), V4 reverb recovery/mix (7025), V3 reverb driver (12AT7), V2 Vibrato preamp (7025), V1 Normal preamp (7025), consistent with the factory schematic's stage order and matching layout wiring. The physical socket sequence is not used to invent output-tube V7–V10 designators.

For all noval dual triodes used here, manufacturer basing designates pins 1/2/3 as triode unit 2 (plate/grid/cathode) and pins 6/7/8 as triode unit 1 (plate/grid/cathode); heater = pins 4, 5 and 9. On 6.3 V heater wiring, pins 4 and 5 are strapped together and pin 9 is the other heater leg. This basing rule is not a claim that every physical heater jumper has already been individually followed in the layout.

## 2. V3 — 12AT7 reverb driver, both sections paralleled

| Socket pin(s) | Electrode | Factory circuit connection | Evidence |
|---|---|---|---|
| 1 and 6 | Both plates | Joined plate node feeding TR4 (125A20B) primary; both triodes operate in parallel | Factory schematic topology + standard 12AT7 basing |
| 2 and 7 | Both grids | Joined input node; driven from Vibrato dry node through 500 pF; 1 MΩ grid reference to ground | Factory schematic topology + standard basing |
| 3 and 8 | Both cathodes | Joined cathode node; 2.2 kΩ cathode resistor with 25 µF bypass to ground | Factory schematic topology + standard basing |
| 4 and 5 | Heater | Strapped together to one 6.3 VAC heater leg | Standard basing; individual physical strap to be checked on layout |
| 9 | Heater | Other 6.3 VAC heater leg | Standard basing; individual physical route to be checked on layout |

**Important:** V3 is not a single-triode driver. The two 12AT7 sections are paralleled at their corresponding electrode nodes. Do not model two independent gain stages.

## 3. V4 — 7025 reverb recovery and wet/dry mix driver

| Socket pin | Electrode | Factory circuit connection | Evidence |
|---|---|---|---|
| 1 | Triode unit 2 plate | Recovery-stage plate node with 100 kΩ plate load to D (+410 V); output through 0.003 µF to Reverb control | Factory schematic stage topology + standard 7025 basing |
| 2 | Triode unit 2 grid | Reverb tank return through 220 kΩ grid-feed resistor | Factory schematic stage topology + standard basing |
| 3 | Triode unit 2 cathode | Shared cathode node E with 820 Ω / 25 µF network | Factory schematic/layout node marking + standard basing |
| 6 | Triode unit 1 plate | Wet/dry mix-driver plate node with 100 kΩ plate load to D (+410 V); output through 0.1 µF to tremolo/intensity/mixer path | Factory schematic stage topology + standard basing |
| 7 | Triode unit 1 grid | Mix node: dry Vibrato feed via 3.3 MΩ in parallel with 10 pF, and wet Reverb-control return via 470 kΩ; 220 kΩ grid reference | Factory schematic stage topology + standard basing |
| 8 | Triode unit 1 cathode | Same shared cathode node E as pin 3; 820 Ω / 25 µF network | Factory schematic/layout node marking + standard basing |
| 4 and 5 | Heater | Strapped together to one 6.3 VAC heater leg | Standard basing |
| 9 | Heater | Other 6.3 VAC heater leg | Standard basing |

Pins 3 and 8 share node E; they are not independent cathode-bias networks. The 470 kΩ wet-return feed is distinct from the 500 pF reverb-send coupling branch.

## 4. V5 — 12AX7 tremolo oscillator and optocoupler lamp driver

| Socket pin | Electrode | Factory circuit connection | Evidence |
|---|---|---|---|
| 1 | Triode unit 2 plate | Oscillator plate node; 220 kΩ plate-load branch from B (+458 V) | Factory schematic oscillator topology + standard 12AX7 basing |
| 2 | Triode unit 2 grid | Phase-shift oscillator feedback node; connected into the factory 0.02 µF / 0.01 µF timing network and 1 MΩ reference network | Factory schematic oscillator topology + standard basing |
| 3 | Triode unit 2 cathode | Oscillator cathode network including 2.7 kΩ and bypass/timing components shown on C-FD sheet | Factory schematic oscillator topology + standard basing |
| 6 | Triode unit 1 plate | Optocoupler lamp-driver plate/output node; 100 kΩ feed from B (+458 V) | Factory schematic lamp-driver topology + standard basing |
| 7 | Triode unit 1 grid | Oscillator-derived lamp-driver control node | Factory schematic topology + standard basing |
| 8 | Triode unit 1 cathode | Lamp-driver cathode network; 10 MΩ bleeder path shown in factory circuit | Factory schematic topology + standard basing |
| 4 and 5 | Heater | Strapped together to one 6.3 VAC heater leg | Standard basing |
| 9 | Heater | Other 6.3 VAC heater leg | Standard basing |

The optocoupler LDR is external to the V5 socket and shunts the Vibrato intensity control path. The Vibrato pedal switch is a separate control interface; it is not the LDR.

## 5. V6 — 12AT7 long-tailed-pair phase inverter

| Socket pin | Electrode | Factory circuit connection | Evidence |
|---|---|---|---|
| 6 | Triode unit 1 plate | 82 kΩ plate-load branch; hot phase output through 0.1 µF coupling capacitor to the V7/V8 output-grid phase bus | Factory schematic topology + standard 12AT7 basing; phase-group designators cross-checked |
| 1 | Triode unit 2 plate | 100 kΩ plate-load branch; cold phase output through 0.1 µF coupling capacitor to the V9/V10 output-grid phase bus | Factory schematic topology + standard basing; phase-group designators cross-checked |
| 7 | Triode unit 1 grid | Main channel-mixer input through 0.001 µF; 1 MΩ return to PI tail junction | Factory schematic topology + standard basing |
| 2 | Triode unit 2 grid | 1 MΩ return to PI tail junction; additional 0.1 µF coupling from NFB node shown in the detailed source-derived trace | Factory schematic/layout cross-trace + standard basing |
| 3 and 8 | Both cathodes | Joined cathode node; 470 Ω to PI tail junction | Factory schematic topology + standard basing |
| — | Tail/NFB network | Both 1 MΩ grid returns meet at tail junction; 22 kΩ from tail junction to NFB node; 820 Ω from speaker-secondary hot node to NFB node; 100 Ω from NFB node to ground | Factory schematic topology; absolute OT winding polarity still requires phase verification |
| 4 and 5 | Heater | Strapped together to one 6.3 VAC heater leg | Standard basing |
| 9 | Heater | Other 6.3 VAC heater leg | Standard basing |

The 82 kΩ / 100 kΩ phase assignment and pin numbering are now expressed as an electrode-level map rather than generic A/B labels. The NFB network topology is traceable; the absolute secondary-to-primary phase convention must still be verified before declaring the loop sign and stability result.

## 6. Jack terminal naming convention

All jack connectivity records in the canonical netlist shall use functional terminal names:
- `TIP`: signal contact;
- `SLEEVE`: shield/ground contact;
- `NORMAL`: switched contact, only where the factory jack symbol shows a normalled contact.

A jack with only tip and sleeve and no drawn switched contact is represented with only those two terminals. No manufacturer lug numbering is required. The exact normal-contact truth table is determined from the factory symbol and layout wiring, not from a generic jack assumption.

## 7. Items deliberately not overclaimed

- This ledger closes the electrode-to-function assignments for V3–V6 using factory circuit topology and standard tube basing.
- It does not claim that every heater jumper has been individually followed across all ten sockets.
- It does not infer a factory tank model number from the external reverb-unit symbol.
- It does not infer TR3/TR4 winding resistance, inductance, leakage or absolute dot polarity from the transformer part numbers.
- It does not claim a complete connected netlist or any SPICE validation run.

## 8. Primary drawings

- Factory AB763 C-FD schematic: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763.pdf
- Matching factory AB763 C-FD layout: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf


## 9. Manufacturer basing references

- RCA 12AT7 data sheet (manufacturer basing: pins 1–3 = unit 2; pins 6–8 = unit 1; heater 4/5/9): https://frank.pocnet.net/sheets/049/1/12AT7.pdf
- 12AX7/7025 ECC83S data sheet (NOVAL pin configuration and heater centre tap): https://audio.parts/wp-content/uploads/2025/11/ecc83s.pdf

The two manufacturer pin diagrams agree on the numbered electrode arrangement used above. The factory C-FD drawings remain authoritative for which socket electrode is connected to which circuit node.
