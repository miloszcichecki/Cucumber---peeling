# AB763 integrated-reference checkpoint — R0.6

**Date:** 2026-12-03  
**Repository:** miloszcichecki/Cucumber---peeling  
**Branch:** main  
**Checkpoint HEAD:** 554af5e277fb2488e27dddea06ee4bd96c405f95  
**Overall:** ACTIVE ENGINEERING — corrected factory reference ready for V2A discrete replacement design; no production release.

## 1. Canonical corrected reference

R0.8 is the current full factory-reference revision:
- circuits/AB763_FACTORY_REFERENCE_FULL_R0.8_NORMAL.cir
- circuits/AB763_FACTORY_REFERENCE_FULL_R0.8_VIBRATO.cir

R0.8 preserves the full AB763 C-FD reference paths and corrects:
1. Input 1 HIGH / Input 2 LOW switched-jack normal contacts.
2. TMB/Volume controls as explicit three-terminal physical potentiometer models.

R0.7 remains unchanged historical evidence. Do not resume design work from the R0.7 input-jack state.

## 2. Input-jack correction

The R1.33 ledger was wrong: it grounded Input 2 TIP when Input 2 was empty. Correct factory state:
- Input 1 plugged: Input 1 NORMAL opens.
- Input 2 empty: Input 2 NORMAL connects Input 2 TIP to Input 1 TIP.
- The two 68 kΩ grid-feed resistors are then in parallel (34 kΩ effective series path) for Input 1 HIGH.
- Input 1 empty / Input 2 plugged: Input 1 NORMAL grounds Input 1 TIP, producing the 6 dB Input 2 LOW divider.
- The 1 MΩ leak remains at Input 1 TIP, on the jack side.

Corrected ledger: sources/AB763_CFD_INPUT_JACK_TERMINAL_LEDGER_R1.34.md. R1.33 is historical and superseded for the two-jack normal-contact interpretation.

## 3. Physical potentiometers

The tone stack is the original passive Fender topology, with physical pot component models rather than frozen resistor pairs:
- Treble: CTS 450G 450GT25K254A2S candidate, 250 kΩ-A.
- Bass: CTS 450G 450GT25K254A2S candidate, 250 kΩ-A.
- Middle: CTS 295 295T220K103A21 candidate, 10 kΩ-A.
- Volume: CTS 450G 450GT25K105A2S candidate, 1 MΩ-A.

R0.8 POT3 subcircuits retain all three terminals, full track, moving tap, audio taper and finite wiper contact. Current nominal reference position is 50% shaft travel. CTS 295 detailed taper, datasheet/checksum, orderability, sample resistance/wiper data and rack mechanical fit remain open. No MPN is a purchasing freeze.

Candidate record: docs/AB763_TMB_PHYSICAL_POTENTIOMETER_CANDIDATES_R0.1.md. User binding rules: docs/AB763_PHYSICAL_IMPLEMENTATION_CONSTRAINTS_R0.1.md.

## 4. Completed corrected workflows

### Full R0.8 integrated reference
- Workflow 47136761046 — SUCCESS.
- Artifact 15740238748.
- ngspice 45.2; both NORMAL and VIBRATO decks reached 3.000 s.
- Output RMS values are execution diagnostics only, not hardware/voicing acceptance targets.
- Report: reports/AB763_R0.8_FULL_REFERENCE_INTEGRATION_R0.1.md.

### M-036 V2A large-signal reference
- Corrected workflow 47136668541 — SUCCESS.
- Artifact 15740540221.
- Six 1 kHz levels: 10 mV, 50 mV, 100 mV, 250 mV, 500 mV and 1 V peak.
- Corrected Input 1 HIGH / Input 2 empty normalled state; physical three-terminal TMB/Volume pot models; 10,000 samples in 50–100 ms window.
- At 100 mV input: V2A plate gain 33.165 dB (about 45.5 V/V), THD 0.4251%.
- At 1 V: gain compression 0.3007 dB, THD 4.6889%, Vgk remains −3.0918 to −1.0906 V; no positive G1.
- M-036 PASS within the 12AX7-as-7025 Koren model's negative-grid envelope. It is a tube-reference simulation, not physical Fender hardware measurement.
- Report: reports/AB763_R0.8_V2A_LARGE_SIGNAL_M-036_R0.3.md.

M-036 R0.2 is superseded for factory HIGH-input use because its Input 2 empty state was grounded, not normalled to Input 1. Do not use R0.2 source-to-plate results for design matching.

## 5. Prior work retained without repetition

- M-034 combined Normal/reverb load-equivalent validation remains PASS for the no-wet Vibrato-dry target.
- M-035 tremolo control range remains completed; model-derived LDR/neon physics is not physical validation.
- Existing V2A DC, local AC, impedance and paired-port results remain reusable. Do not repeat them unless a specific corrected boundary invalidates them.
- No new measurements are authorized merely to expand a chart or sweep. Each new test must resolve a specific hardware decision.

## 6. Secondary private repository disposition

The user's secondary repository miloszcichecki/Fender-Twin-Reverb-simulator- was consulted read-only after the user said it could be used if needed. No files or branches were modified there.

Reusable reference:
- CTS physical potentiometer order-code candidates and their prior manufacturer-code screen.
- The corrected HIGH/LOW jack-normal logic.

Do not copy the prior T1-A OPA1655/BC550C candidate directly into production. Its old deck uses fixed resistor pairs instead of physical pots, 2.2 µF output coupling instead of the factory 47 nF V2A-to-TMB coupling, a 1 MΩ TMB-input return not present in the factory reference, and a third-party Cordell BC550C proxy. It is candidate history only, not a validated production block.

## 7. Next action — V2A discrete replacement design

Begin the V2A replacement against the corrected R0.8 reference. First define the candidate block boundary and physical part population:
- preserve the actual 47 nF V2A-to-TMB coupling interface and exact passive tone-stack topology;
- use only orderable physical PCB components and their traceable models;
- model the CTS potentiometers as real three-terminal controls, not fixed resistors;
- include only physical components in the production signal path; external stimulus/instrument models must remain clearly outside the PCB circuit;
- compare candidate gain, input/output impedance, loaded response, headroom and distortion against the corrected M-036 target and already accepted two-port results;
- use the approved ±15 V rack platform and preserve the user's input-label requirement; do not silently substitute the private repository's old product labels.

The private T1-A candidate is not the default solution. Screen a physically realizable candidate topology using exact selected device order codes and qualified device models. Do not run broad sweeps until a candidate and a decision-relevant uncertainty are identified.

**No complete discrete BOM, production netlist, schematic, PCB or fabrication release exists yet.**
