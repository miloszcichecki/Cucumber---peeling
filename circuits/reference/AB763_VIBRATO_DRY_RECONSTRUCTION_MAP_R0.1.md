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

`Guitar input → Vibrato V1A/7025 → TMB + Bright/Volume → Vibrato V1B/7025 → dry coupling/node → dry mix-driver stage → Vibrato mix/output coupling → 12AT7 LTP PI → 4 × 6L6GC push-pull → output transformer → 4 Ω load`

The global NFB path returns from the transformer secondary through the factory feedback divider to the PI tail network. The exact winding polarity and loop sign must be proven from the drawing and verified with a correctly signed return-ratio test.

## 2. Vibrato input and first gain stage

Legacy source transcription records:
- Input 1 jack with normalled contact;
- 68 kΩ input grid stopper;
- 1 MΩ input leak connected at the jack tip side of the stopper;
- 7025 / 12AX7-family first triode;
- 100 kΩ plate load;
- 1.5 kΩ cathode resistor;
- 25 µF cathode bypass.

The '65 Twin manual specifies Input 1 impedance of 1 MΩ and Input 2 impedance of 136 kΩ, with Input 1 providing 6 dB more gain. The precise jack switching/contact net must be read from the factory drawing; do not replace the two-jack network with a guessed simplified resistor.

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

The electrical pot endpoints, wiper connections and physical lug numbering must be separately transcribed. The layout does not authorize guessing a modern pot's physical pin numbering. Preserve the actual source/load impedance and control taper; do not substitute an ideal-source textbook tone stack.

## 4. Vibrato second gain stage and dry coupling

Legacy source transcription records:
- second 7025 / 12AX7-family triode;
- 100 kΩ plate load;
- 820 Ω / 25 µF cathode network at factory boxed node [A];
- 20 nF coupling to the Vibrato dry node.

**Shared-node issue [A]:** the factory node [A] cathode network is shared by the Normal-channel second stage and the Vibrato-channel second stage. The Normal signal path is excluded, but the electrical loading contribution of the second triode must be assessed before deciding how to represent the original Vibrato operating point. No virtual Normal audio channel is to be added by assumption.

## 5. Dry mix-driver stage and excluded branches

The factory dry path reaches the mix-driver grid through the 3.3 MΩ path (with 10 pF across it) and a 220 kΩ grid-leak reference. The mix-driver triode is a required dry-signal gain stage even though the spring-reverb module is excluded. Its plate is coupled through 100 nF toward the Vibrato output/mixer network.

**Shared-node issue [E]:** the mix-driver cathode network is shown as 820 Ω / 25 µF at boxed node [E], shared in the factory circuit with the reverb-recovery triode. The reverb module is excluded. The effect of removing that triode on the retained dry mix-driver bias/current must be resolved from the original schematic and device operating point; do not assume the shared 820 Ω value remains an equivalent standalone bias network.

**Omitted loading branches:**
- factory 500 pF reverb-send branch at the dry node;
- optical Intensity/LDR loading at the mix-driver output.

The agreed dry-only boundary excludes the actual reverb and optical modulation circuits. Any retained passive loading or omitted-branch correction must be source-backed and explicitly recorded; do not insert an arbitrary dummy photocell or compensation network.

## 6. Vibrato output and phase inverter

The Vibrato output/mixer interface uses a 220 kΩ mixing branch and a 1 nF coupling interface toward the PI input in the legacy factory transcription. The original Normal-channel mixer branch is excluded. Reconstruct the exact dry-route node and loading directly from C-FD before freezing the endpoint.

Factory PI source facts:
- 12AT7 long-tailed-pair;
- plate loads 82 kΩ and 100 kΩ;
- 470 Ω cathode link;
- 22 kΩ tail resistor;
- 1 MΩ grid-return resistors to the tail junction;
- two 100 nF output coupling capacitors.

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

Factory C-FD source transcription and legacy PSU notes identify:
- original HT secondary: 340-0-340 VAC;
- rectifier diode network and standby switching;
- high-voltage rails marked approximately +460 V, +458 V and +410 V, with a fixed-bias reference around −52 V;
- three capacitor markings read as 70 µF / 350 V and two 220 kΩ / 1 W resistors in the reservoir/filter region;
- reservoir node feeding the OT primary centre tap / output-stage plates;
- choke and downstream B/C/D filter/dropper network;
- 6.3 V heater/pilot-light winding.

**Important transcription hold:** a legacy engineering note simplified the reservoir as two 70 µF capacitors in series and described a six-diode arrangement. The accessible text extraction of the factory C-FD page shows three 70-350 capacitor labels and multiple rectifier symbols. Do not lock either count/topology from that summary alone. Trace each capacitor, diode, balancing resistor, standby contact and node directly on the factory drawing image before the netlist is frozen. Record the exact rectifier device count/type only after that visual pin-to-pin check.

These are source-transcription anchors, not proof that the legacy Hammond 290FEX replacement model exactly reproduces the factory transformer. Recheck all values and connections against the high-resolution C-FD schematic before netlist freeze.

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
