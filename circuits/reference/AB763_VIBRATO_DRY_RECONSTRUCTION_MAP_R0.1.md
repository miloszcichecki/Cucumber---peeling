> **Scope/status notice (2026-12-02): PARTIAL SUBSYSTEM WORKSHEET — NOT THE CANONICAL AB763 REFERENCE.** This dry-path map predates the governing full-factory-reference decision. It covers selected Vibrato-channel dry-path elements only; it omits the complete Normal channel, full reverb/tank path, full optical tremolo, and other factory interactions. Retain it as source-tracing evidence, not as a complete or independently approved circuit.

# AB763 Vibrato dry reference — first-pass reconstruction map R0.1

**Status:** source-derived transcription map; not yet a complete pin-to-pin schematic or SPICE netlist.  
**Governing source:** Fender factory Twin Reverb AB763 C-FD schematic and matching C-FD layout; see [source register](../../sources/AB763_CFD_SOURCE_REGISTER.md).

## Scope represented here

Reconstruct the original Fender Twin Reverb AB763 reference for the agreed dry Vibrato signal path, including the original high-voltage supply, fixed-bias system, heater supply, 12AT7 phase inverter, four-tube 6L6GC push-pull output stage, output transformer, 4-ohm load and global NFB.

Excluded from the project reference:
- Normal-channel audio path;
- spring-reverb module;
- optical tremolo/modulation system.

This is not permission to erase electrical interactions from the factory drawing without analysis. Shared cathode nodes and omitted-branch loading are explicitly called out below.

## 1. Signal-path skeleton

`Guitar input → V2A/7025 → TMB + Bright/Volume → V2B/7025 → dry coupling/node → V4B dry mix-driver stage → Vibrato mix/output coupling → 12AT7 LTP PI → 4 × 6L6GC push-pull → output transformer → 4 Ω load`

The global NFB path returns from the transformer secondary through the factory feedback divider to the PI tail network. The exact winding polarity and loop sign must be proven from the drawing and verified with a correctly signed return-ratio test.

## 2. Vibrato input and first gain stage

Legacy source transcription records:
- Input 1 (HIGH) and Input 2 (LOW) jacks, each with a normalled contact;
- separate 68 kΩ series/grid resistors from each jack tip to the common V2A grid node;
- 1 MΩ input leak connected from Input 1 tip to ground, on the jack side of its 68 kΩ resistor;
- with Input 2 empty, its normalled contact grounds that jack tip and the two 68 kΩ paths load the active Input 1 path in parallel; with Input 1 empty, its normalled contact grounds that tip and Input 2 is attenuated by the two 68 kΩ paths (nominally 6 dB, 136 kΩ input impedance).
- 7025 / 12AX7-family first triode;
- 100 kΩ plate load;
- 1.5 kΩ cathode resistor;
- 25 µF cathode bypass.

The '65 Twin manual specifies Input 1 impedance of 1 MΩ and Input 2 impedance of 136 kΩ, with Input 1 providing 6 dB more gain. The normalled-contact function and 68 kΩ/68 kΩ input behaviour are cross-checked against an independent Twin AB763 circuit transcription. The physical jack lug numbers and exact switch-contact wiring still must be traced from the C-FD drawing/layout; do not replace the two-jack network with a guessed simplified resistor.

**Input topology cross-check:** the independent Twin AB763 reference describes the two 68 kΩ paths as the familiar 34 kΩ effective path for Input 1 with Input 2 unoccupied, and the 6 dB / 136 kΩ low-input behaviour for Input 2 with Input 1 unoccupied. Treat these as a cross-check of the jack network, not as a substitute for tracing the exact C-FD switch lugs.

## 3. Twin-specific Vibrato TMB, Bright and Volume

Factory layout/source audit records:
- Bass: 250 kΩ-A;
- Middle: 10 kΩ-A;
- Treble: 250 kΩ-A;
- Volume: 1 MΩ-A;
- tone-stack slope resistor: 100 kΩ;
- treble capacitor: 250 pF;
- bass capacitor: 100 nF;
- middle capacitor: 47 nF;
- switched Bright capacitor: 120 pF across the Volume control.

The electrical functions can be cross-checked as follows: the 250 kΩ treble control's wiper is the tone-stack output; the 250 kΩ bass control is used as a variable resistor between the bass-cap and mid-cap branches; the 10 kΩ middle control varies the lower stack return to ground. The treble-wiper output feeds the top of the 1 MΩ Volume control, whose wiper drives the V2B grid. The switched 120 pF Bright capacitor bridges the Volume control's top and wiper when enabled. These functional endpoints are cross-checked against an independent Twin AB763 transcription; exact C-FD junctions and physical pot lug numbers remain OPEN until directly traced. Do not infer physical lugs from a modern pot datasheet without fixing the viewing orientation.

## 4. Vibrato second gain stage and dry coupling

Legacy source transcription records:
- V2B (7025 / 12AX7-family) triode;
- 100 kΩ plate load;
- 820 Ω / 25 µF cathode network at factory boxed node [A];
- 20 nF coupling to the Vibrato dry node.

**Shared-node issue [A]:** the factory node [A] cathode network is shared by the Normal-channel second stage and the V2B Vibrato-channel second stage. The Normal signal path is excluded, but the electrical loading contribution of the second triode must be assessed before deciding how to represent the original Vibrato operating point. No virtual Normal audio channel is to be added by assumption.

## 5. Dry mix-driver stage and excluded branches

The factory dry path reaches the V4B mix-driver grid through 3.3 MΩ with 10 pF in parallel. The grid also has a 220 kΩ ground leak and a separate 470 kΩ feed from the reverb-recovery output. That 470 kΩ branch is part of the factory grid-node loading even though the reverb signal source is excluded from the dry-only project. The V4B dry mix-driver triode is a required dry-signal gain stage. Its plate is coupled through 100 nF toward the Vibrato output/mixer network. The output node also sees the factory Intensity/LDR loading branch before the Vibrato 220 kΩ mixer resistor.

**Shared-node issue [E]:** the V4B mix-driver cathode network is shown as 820 Ω / 25 µF at boxed node [E], shared in the factory circuit with the reverb-recovery triode. The reverb module is excluded. The effect of removing that triode on the retained dry mix-driver bias/current must be resolved from the original schematic and device operating point; do not assume the shared 820 Ω value remains an equivalent standalone bias network.

**Omitted loading branches requiring explicit comparison:**
- factory 500 pF reverb-send branch at the V2B dry node;
- 470 kΩ reverb-return feed into the V4B grid node (with its source-side coupling network);
- optical Intensity/LDR loading at the V4B output node.

Do not silently remove these branches and call the result factory-equivalent. Compare the full factory-connected loading against the dry-only boundary and document the resulting gain/phase and operating-point changes.

The agreed dry-only boundary excludes the actual reverb and optical modulation circuits. Any retained passive loading or omitted-branch correction must be source-backed and explicitly recorded; do not insert an arbitrary dummy photocell or compensation network.

## 6. Vibrato output and phase inverter

The Vibrato output/mixer interface uses a 220 kΩ mixing branch and a 1 nF coupling interface toward the PI input in the legacy factory transcription. The original Normal-channel mixer branch is excluded. Reconstruct the exact dry-route node and loading directly from C-FD before freezing the endpoint.

Factory PI source facts, with stage-side details currently cross-checked against an independent Twin AB763 transcription but not yet signed off pin-by-pin against C-FD:
- 12AT7 long-tailed-pair; driven half uses the 82 kΩ plate load, feedback half uses the 100 kΩ plate load;
- 470 Ω cathode link and 22 kΩ tail resistor;
- both 1 MΩ grid returns reference the tail junction;
- 1 nF input coupling into the driven half;
- 100 nF coupling from the feedback network to the other PI grid;
- two 100 nF output coupling capacitors to the two 6L6 phase buses;
- global NFB divider uses 820 Ω from OT secondary and 100 Ω to ground, with the feedback signal returned to the PI tail network.

The functional driven/feedback halves are cross-checked; the assignment to V6 physical pins 1/2/3 versus 6/7/8 and the exact factory junctions still require direct C-FD tracing.

The PI must be connected to the real output-stage grid-return/bias networks, not terminated in an arbitrary ideal load.

## 7. Output stage, transformer, speaker load and NFB

Factory Twin architecture:
- four 6L6GC output tubes in push-pull pairs;
- fixed negative bias;
- two 220 kΩ grid-leak branches;
- four 1.5 kΩ control-grid stoppers;
- four 470 Ω screen resistors;
- output transformer and 4 Ω speaker connection;
- global NFB from the secondary to the PI tail network, factory divider 820 Ω / 100 Ω.

Original transformer identity on the C-FD drawing is TR3 125A29A. A Hammond 1750W is a replacement-equivalent candidate, not the original factory transformer. Keep the two separate in the model/source register.

## 8. High-voltage, bias and heater supplies

Direct visual review of the factory C-FD schematic (PDF page 1) confirms:
- original HT secondary: 340-0-340 VAC;
- two rectifier legs, each with three series silicon diodes (six diodes total);
- standby switching in the HT path after rectification;
- two 70 µF / 350 V reservoir sections in series, with two 220 kΩ / 1 W balancing resistors, one across each section;
- reservoir node A feeding the OT primary centre tap / output-stage plate supply;
- factory choke TR2 (125C1A) from node A toward node B;
- three downstream 20 µF / 525 V filter capacitors at nodes B, C and D;
- 4.7 kΩ and 1 kΩ dropping resistors in the B/C/D decoupling chain (exact endpoint order to be transcribed into the connection table);
- separate fixed-bias supply and 6.3 V heater/pilot-light winding.

**Correction to the earlier OCR note:** the three 70-350 labels were an extraction/reading error. The factory schematic image shows two 70 µF / 350 V reservoir sections; the three downstream filter sections are 20 µF / 525 V. The matching layout is used for physical wiring context, not to override the schematic. These observations do not yet constitute a complete pin-to-pin PSU netlist. The Hammond 290FEX remains a separately labelled replacement candidate, not the factory TR1 model.

## 9. Required transcription table before netlist freeze

For every component and connection, record:
- factory designator (if shown);
- value and rating;
- both electrical endpoints / node names;
- tube section and pin number where applicable;
- source page/region;
- confidence: confirmed / cross-checked / unresolved;
- model provenance and limitations if represented in SPICE.

## 10. Explicit unresolved items

1. Complete factory pin-to-pin transcription, including every Vibrato dry path component and tube pin.
2. V4B grid-node loading from the 470 kΩ reverb-return branch and its source coupling; quantify before excluding it.
3. PI driven/feedback physical pin assignment and exact coupling/NFB junctions; cross-checked topology is not yet a primary-source pin trace.
2. Exact input jack normalled-contact topology for the selected Input 1 reference.
3. [A] shared cathode loading after excluding Normal-channel audio.
4. [E] shared cathode loading after excluding reverb recovery.
5. Dry-node effect of removing the 500 pF reverb-send branch.
6. Dry output loading after removing the Intensity/LDR circuit.
7. Exact Vibrato mixer/PI input node and source impedance.
8. Factory TR1/TR2/TR3 parameters versus practical Hammond replacement candidates.
9. NFB winding polarity, sign convention and stability measurement method.
10. Validity range of the 6L6GC/12AX7/12AT7 models, especially positive-grid and high-drive operation.

**Freeze rule:** do not call this a complete schematic until all ten items are closed or explicitly accepted as bounded limitations. Do not begin full-circuit measurement or block replacement before that freeze.
