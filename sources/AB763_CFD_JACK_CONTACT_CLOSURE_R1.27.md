# AB763 C-FD external jack and footswitch contact closure — R1.27

**Date:** 2026-12-02  
**Branch:** main  
**Scope:** factory C-FD external interfaces only. This is a terminal-closure ledger, not a complete amplifier netlist or a simulation result.

## Primary evidence inspected

- Factory electrical schematic, C-FD: https://img1.wsimg.com/blobby/go/1ea1afec-65fc-4884-8a57-feba2037cbeb/downloads/Fender-Twin-Reverb-AB763-Schematic.pdf
- Matching factory chassis layout, C-FD: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf
- The schematic and layout were inspected as full-page source images, not inferred from OCR alone.
- Independent cross-check only (not authority over the factory drawing): https://circuitcodex.com/amps/ab763-twin/

## Contact conventions

For the functional matrix below, tip is the signal contact and sleeve is chassis/signal return where the factory drawing shows a grounded return. “Normalled” means the jack's spring contact is a separate contact that changes state when a plug is inserted. Do not equate that with a switch wired externally across tip and sleeve.

The factory sheets do not provide a numbered jack-manufacturer lug drawing. Independent AB763 circuit analysis confirms the input-jack operating states: an unplugged input jack's normal contact grounds its own tip node; plugging in opens that short. Thus, with only Input 1 used, the unused Input 2 jack grounds its tip and its 68 kΩ resistor participates in the parallel input loading; with only Input 2 used, the unused Input 1 jack grounds its tip and the two 68 kΩ resistors form the −6 dB divider. The Input 1 1 MΩ leak remains connected on the jack side of its 68 kΩ resistor. Therefore electrical function can be closed where the schematic shows it, but physical lug numbers and jack part numbers remain OPEN until a source with the actual jack hardware/pinout is found. No guessed lug numbers are introduced.

## Jack-by-jack closure matrix

| Interface | Factory electrical connection / state | Contact interpretation | Status |
|---|---|---|---|
| NORMAL INPUT 1 | Tip feeds its own 68 kΩ grid path; 1 MΩ leak is connected from the jack-side tip node to ground. The jack's normal contact participates in the two-input loading network. | Switched input jack; do not move the 1 MΩ leak to the tube-grid side of the 68 kΩ resistor. Exact spring-to-tip normalled state and lug numbering are not stated by the drawing. | Functional topology CLOSED; physical contact map OPEN |
| NORMAL INPUT 2 | Tip feeds its own 68 kΩ grid path; its normalled contact participates in the HIGH/LOW input network with Input 1. | Switched input jack; preserve the factory normalled contact rather than replacing both inputs with two independent ideal sources. Exact lug assignment/state table not explicitly dimensioned. | Functional topology CLOSED; physical contact map OPEN |
| VIBRATO INPUT 1 | Same arrangement as Normal Input 1: 68 kΩ path and 1 MΩ leak at the jack-side tip node. | Switched input jack; same caution about the normalled contact and 1 MΩ location. | Functional topology CLOSED; physical contact map OPEN |
| VIBRATO INPUT 2 | Same arrangement as Normal Input 2: separate 68 kΩ path and normalled-contact interaction. | Switched input jack; preserve the factory two-input loading network. | Functional topology CLOSED; physical contact map OPEN |
| VIBRATO PEDAL | The pedal jack connects to the tremolo oscillator's footswitch-control junction. The external pedal switch is a shunt control for the oscillator; it is not in the guitar audio path. | Two-conductor footswitch interface. The switch closes the oscillator footswitch junction to ground to enable oscillation; with the pedal contact open, the 2.2 MΩ path pulls the oscillator grid negative and stops oscillation. Exact jack's internal normal contact and physical lug numbering are not established by the layout. | Functional switch action CLOSED; jack hardware/lugs OPEN |
| REVERB PEDAL | The pedal jack connects to the reverb mute/shunt point shown in the factory schematic. The pedal switch shunts the reverb-return signal path to its return, rather than switching the tank driver supply. | Two-conductor footswitch interface. Contact open = reverb return available; contact closed = reverb return muted. Exact jack's internal normal contact and physical lug numbering are not established by the layout. | Functional switch action CLOSED; jack hardware/lugs OPEN |
| REVERB INPUT (tank send) | Tip is driven from the TR4 125A20B secondary; sleeve/return is the tank signal return. This is the amplifier-to-tank connection. | Dedicated tank jack; no factory normalled switching function is drawn. | Signal role CLOSED; hardware/lug detail OPEN |
| REVERB OUTPUT (tank return) | Tank output tip feeds the V4A recovery input network (220 kΩ grid-return element); sleeve/return is signal return. This is the tank-to-amplifier connection. | Dedicated tank jack; no factory normalled switching function is drawn. | Signal role CLOSED; hardware/lug detail OPEN |
| SPKR | OT TR3 125A29A secondary hot feeds the speaker output; the secondary return is grounded. Factory system rating is 4 Ω. | Main speaker output. The schematic shows the internal speaker load on this output. | Electrical role CLOSED; jack internal contacts OPEN |
| EXT SPKR | External speaker connection is shown on the same OT secondary output system as the main speaker connection. | External speaker is electrically parallel with the main speaker output in the factory output interface. The drawing does not provide a reliable internal normalled-contact truth table for the physical jack. | Parallel signal topology CLOSED; jack internal contacts OPEN |

## Important netlist consequences

1. Keep all four instrument input jacks as separate switched-jack objects or equivalent explicit contact subcircuits. Do not collapse HIGH/LOW into a single input resistor.
2. Keep the 1 MΩ Input 1 leaks on the jack-side nodes, before their respective 68 kΩ resistors.
3. Model the Vibrato and Reverb pedals as external switch states with explicit OPEN and CLOSED cases. They are not equivalent to deleting the tremolo or reverb circuitry.
4. Keep Reverb Input and Reverb Output as two separate external tank interfaces. Do not short the tank send to return or replace either jack with an arbitrary resistor.
5. Keep SPKR and EXT SPKR as separate connectors on the same output-secondary network. The total load model must account for the actual combined load; do not automatically place two 4 Ω loads in parallel.
6. No physical jack lug numbers, manufacturer part numbers, or unshown normalled-contact states are fabricated in this revision. The Vibrato pedal switch polarity above is corrected against the independent circuit explanation: OPEN disables; CLOSED-to-ground enables.

## Evidence limitation / next terminal work

The factory schematic closes the signal-level function of the input, footswitch, tank and speaker interfaces. The layout identifies the physical jack locations and their names, but it does not number the jack lugs or show a sufficiently explicit contact-mechanics legend. Consequently, claiming a fully closed physical jack contact truth table would exceed the evidence. The remaining work is to locate a primary Fender jack assembly/service parts drawing or a legible original jack wiring detail, then bind tip, sleeve, switch and normal contacts to physical lugs. Until then, the OPEN hardware fields above must remain explicit in the canonical design data.

## Correction note

R1.27 originally inverted the Vibrato pedal switch state. That sentence is superseded by this correction: the footswitch must close the oscillator control line to ground to enable vibrato; an open pedal circuit allows the 2.2 MΩ bias connection to pull the oscillator grid negative and stop oscillation. The factory drawing establishes the switch node; the explicit state interpretation is corroborated by the independent AB763 circuit analysis at https://bench.swellamps.com/preamp-reverb-twin-1963/ (lines 366–373). The four input-jack normal-contact states are likewise corroborated there (lines 218–229).

## Validation state

- Factory schematic/layout image inspection: DONE.
- Functional roles of all named external jacks and footswitches: CLOSED AT SCHEMATIC LEVEL, with the per-interface qualifications above.
- Physical jack lug/contact truth tables: OPEN.
- Complete tube pin-to-net transcription: INCOMPLETE.
- Complete connected factory netlist: NOT ASSEMBLED.
- Full-reference ngspice validation: NOT RUN.
