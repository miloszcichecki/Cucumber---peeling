# AB763 C-FD primary-drawing evidence correction — R1.31

**Date:** 2026-12-02  
**Branch:** main  
**Purpose:** correct over-broad OPEN classifications in R1.24/R1.27 and define the proper use of the two factory drawings.

## Governing evidence

- Factory C-FD electrical schematic: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763.pdf
- Matching factory C-FD chassis wiring layout: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf

The electrical schematic and the physical layout are complementary primary documents. The schematic defines circuit connectivity and tube electrode terminals; the layout shows the physical socket pin circles, component locations, wire routes/colours, jack locations and terminal landings. An absent manufacturer jack datasheet does **not** mean the jack's circuit terminals are unknown.

## Correction to the previous OPEN language

The following distinctions now govern the project:

1. **Jack terminal function vs. manufacturer lug numbering.** The factory drawings allow the electrical terminal paths and jack switching function to be traced. A separate manufacturer's lug-number convention is not needed to define the canonical circuit. Keep tip, sleeve and normal/switch contacts as functional terminals; only a chosen physical jack footprint may require a manufacturer drawing.
2. **Tube pin map vs. independent redraw.** The numbered socket pins on the factory layout and the electrode connections on the schematic are the authority. V3 and V6 must be transcribed directly from those drawings; they must not remain OPEN merely because Circuit Codex was used as an intermediate cross-check. The candidate V6 terminal relationships already listed in R1.23 are to be checked against the numbered factory socket and schematic, not discarded.
3. **Heater winding and socket endpoints.** The factory layout explicitly shows the paired green heater conductors, pilot-light connection and the route labelled “TO ALL 6.3 VOLT HEATERS & PILOT LIGHT”. The noval socket pin circles and octal socket pin circles are present in the layout. Therefore the per-socket heater connections are traceable from the factory layout. Do not retain “not visible in the source” as the reason for OPEN. Transcribe the actual pin endpoints and straps; do not copy Circuit Codex's invalid noval chain. The winding reference/centre-tap connection must be read from the transformer/pilot-light portion of the drawing rather than invented.
4. **Fixed bias.** The factory layout shows the bias subassembly, resistor, rectifier, filter can, 10 kΩ-L control, labelled raw-bias/−52 V wiring and routes to the output stage. The schematic shows the negative-bias network and the two phase-group 220 kΩ grid-return branches. The circuit topology and terminal paths are therefore traceable from the factory pair. The apparent “50|50” can marking versus the 25 µF/50 V transcription is a *specific component-marking/revision discrepancy*, not grounds to classify the entire bias block as unknown.
5. **NFB.** The factory schematic explicitly draws the global feedback path from the speaker-output/OT-secondary node through 820 Ω into the PI tail/reference network, with the 22 kΩ, 100 Ω and additional coupling branch shown. The functional feedback topology is therefore not OPEN. The loop's sign should be confirmed by tracing the complete signal phase through PI, output valves and OT connection; if the drawing does not provide winding dots, represent the transformer polarity as a defined model orientation and verify that the resulting loop is negative. Do not confuse an absent transformer dot convention with an absent feedback circuit.

## Corrected closure classification

| Subsystem | Correct status | What remains, if anything |
|---|---|---|
| Four HIGH/LOW input jacks | Factory functional terminal topology traceable | Transcribe exact normal contacts and wires from the two drawings; no need to wait for jack manufacturer's lug numbering |
| Vibrato and Reverb pedal jacks | Factory switch nodes and control functions traceable | Confirm exact contact state against the drawn switch symbol and physical route |
| Reverb tank input/output jacks | Factory send/return terminal paths traceable | Record jack terminal paths; tank/transformer dynamic model is a separate modelling task |
| SPKR and EXT SPKR | Factory output connector topology traceable | Record normalled/parallel connection exactly; combined cabinet impedance model is separate |
| V3 12AT7 | Physical socket and schematic electrodes are present in primary documents | Finish direct pin-by-pin transcription; no secondary-source dependency |
| V6 12AT7 PI | Physical socket and schematic electrodes are present in primary documents | Finish direct pin-by-pin transcription; confirm hot/cold phase branches |
| 6.3 V heater | Supply pair, pilot lamp and all-heater distribution are shown | Trace each socket's valid pin pair/strap and winding reference from layout |
| Fixed bias | Complete functional block is drawn across schematic/layout | Resolve exact capacitor marking/revision and verify each bias lug/wire endpoint |
| Global NFB | Complete functional loop is drawn on schematic | Verify phase sign through the complete amplifier and encode transformer polarity consistently |
| Complete netlist | Not yet assembled | Must follow the terminal transcription, not substitute for it |

## Required execution rule

Do not leave a factory-drawn terminal OPEN solely because a secondary redraw has a conflict or because a manufacturer-specific component drawing is absent. Re-read the factory schematic and layout at the relevant location, record the exact pin/contact-to-node path, and cite the primary drawing. Use OPEN only for a genuinely illegible, omitted or revision-conflicted detail. Record that specific detail and continue closing the rest of the block.

## Validation

This note is a correction to evidence classification and work method. It is not a claim that the full netlist has been assembled or simulated. Full-reference ngspice validation remains NOT RUN until the complete connected deck exists.
