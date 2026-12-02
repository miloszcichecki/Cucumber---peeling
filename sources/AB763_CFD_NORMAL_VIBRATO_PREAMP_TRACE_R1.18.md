# AB763 C-FD Normal/Vibrato preamp trace — R1.18

**Date:** 2026-12-02  
**Repository:** `miloszcichecki/Cucumber---peeling`, branch `main`  
**Primary source:** C-FD AB763 schematic and layout  
https://schematicheaven.net/fenderamps/twin_reverb_ab763_schem.pdf  
https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf  
**Independent cross-check:** https://circuitcodex.com/amps/ab763-twin/

This revision traces the two complete channel preamp sections through their volume outputs and the shared second-stage cathode node. It records electrical topology and nominal values; pot lug numbering, jack contact mechanics and every wire endpoint remain subject to terminal-level verification.

## 1. Tube and pin convention

V1 and V2 are 7025 dual triodes. Use the standard 7025/12AX7 socket numbering:

| Triode | Plate | Grid | Cathode |
|---|---:|---:|---:|
| A | 1 | 2 | 3 |
| B | 6 | 7 | 8 |
| Heater | 4, 5, 9 | | |

- V1A/V1B = Normal channel.
- V2A/V2B = Vibrato channel.
- Both channels are present in the factory reference and both must remain connected.

## 2. Input-jack networks — both channels

Each channel has two input jacks and two 68 kΩ input resistors:
- Input 1: 68 kΩ series grid stopper.
- Input 2: 68 kΩ series grid stopper.
- Input 1 tip has a 1 MΩ leak to ground on the **jack side** of its 68 kΩ stopper.
- Input 2 jack's normalled contact and the two input paths create the factory high/low input loading; preserve the physical jack switching rather than replacing it with a single ideal source resistor.

The exact jack lug numbers and normalled contact states must be transcribed from the layout. Do not move the 1 MΩ leak to the tube-grid side of the 68 kΩ resistor.

## 3. First triode stage — Normal V1A and Vibrato V2A

Both channels use the same nominal first-stage topology:

| Element | Value | Connection/function |
|---|---:|---|
| Plate load | 100 kΩ | +410 V node D to plate |
| Cathode resistor | 1.5 kΩ | Cathode to ground |
| Cathode bypass | 25 µF / 25 V | Across cathode resistor |
| Input stopper | 68 kΩ | Each jack path to grid |
| Input 1 leak | 1 MΩ | Jack 1 tip to ground, before stopper |
| Tone-stack treble capacitor | 250 pF | From first-stage plate node into treble/slope network |
| Tone-stack slope resistor | 100 kΩ | Plate/slope network |

The C-FD voltage annotations are approximately +260 V plate / +2.0 V cathode for Normal and +250 V plate / +2.0 V cathode for Vibrato. These are source chart values with the drawing's ±20% convention, not simulated results.

## 4. Tone stacks and volume controls

Each channel has its own three-knob Fender tone stack and switched bright capacitor.

| Component | Normal | Vibrato | Function |
|---|---:|---:|---|
| Treble capacitor | 250 pF | 250 pF | From plate/slope node to treble network |
| Slope resistor | 100 kΩ | 100 kΩ | Tone-stack feed |
| Bass capacitor | 0.1 µF | 0.1 µF | Slope node to bass-pot network |
| Bass pot | 250 kΩ-A | 250 kΩ-A | Variable bass leg |
| Middle capacitor | 0.047 µF | 0.047 µF | Slope node to middle-pot leg |
| Middle pot | 10 kΩ-A | 10 kΩ-A | Variable lower stack return |
| Treble pot | 250 kΩ-A | 250 kΩ-A | Treble control; wiper is stack output |
| Volume pot | 1 MΩ-A | 1 MΩ-A | Channel level control |
| Bright capacitor | 120 pF | 120 pF | Switched across volume pot |

The physical pot lug numbering is not frozen here. Preserve the electrical functions: treble wiper is the tone-stack output; bass is the variable inter-capacitor leg; middle varies the lower stack return; bright cap bridges volume top and wiper when switched on.

## 5. Second triode stages and shared cathode node A

### Normal V1B

- Grid is driven from the Normal volume wiper.
- Plate load: 100 kΩ to +410 V node D.
- Cathode: factory boxed node **A**.
- Output coupling capacitor: 0.047 µF.
- Coupled signal feeds the Normal-channel 220 kΩ mixing resistor.

### Vibrato V2B

- Grid is driven from the Vibrato volume wiper.
- Plate load: 100 kΩ to +410 V node D.
- Cathode: the same factory boxed node **A** as V1B.
- Output coupling capacitor: 0.02 µF.
- Coupled signal feeds the Vibrato dry-signal node; that node supplies the reverb send branch and the dry feed toward the V4 mix-driver.

### Shared cathode node A

The factory drawing's boxed **A** explicitly joins the V1B and V2B cathode paths. It is one shared 820 Ω cathode resistor and one 25 µF / 25 V bypass capacitor, not two independent 820 Ω networks.

This is a critical DC/AC interaction:
- V1B current contributes to the bias voltage of V2B;
- V2B current contributes to the bias voltage of V1B;
- neither stage may be simulated as an isolated second triode if the complete factory reference is being reconstructed.

## 6. Channel outputs and shared-system boundaries

- Normal V1B output: 0.047 µF coupling → 220 kΩ Normal mixing resistor → common channel-mix node.
- Vibrato V2B output: 0.02 µF coupling → Vibrato dry node.
- Vibrato dry node branches to:
  - 500 pF reverb-send coupling branch to V3 driver input;
  - dry feed through 3.3 MΩ (with 10 pF across it) toward the V4B mix-driver grid;
  - the remaining Vibrato channel path into the reverb/tremolo mix system.

Do not collapse the Vibrato dry node into the final PI input. It has separate reverb-send, dry-mix and tremolo-controlled branches.

## 7. Nominal channel component inventory

| Subsystem | Nominal components |
|---|---|
| Each input bank | 2 × 68 kΩ, 1 × 1 MΩ input-1 leak, two switched jacks |
| Each first triode | 100 kΩ plate, 1.5 kΩ cathode, 25 µF bypass |
| Each tone stack | 250 pF, 100 kΩ slope, 0.1 µF, 0.047 µF, 250 kΩ treble, 250 kΩ bass, 10 kΩ middle |
| Each volume/bright | 1 MΩ-A volume, 120 pF switched bright |
| Each second triode | 100 kΩ plate; shared A cathode network |
| Shared A network | 820 Ω / 25 µF |
| Normal output | 0.047 µF coupling and 220 kΩ mixer resistor |
| Vibrato output | 0.02 µF coupling; dry-node branches |

## 8. Status

- V1 Normal and V2 Vibrato tube identities and triode pin convention: **SOURCE-TRACE PASS**.
- Both input banks and two 68 kΩ paths per channel: **SOURCE-TRACE PASS** at functional topology level.
- 1 MΩ input-1 leak on jack side of stopper: **SOURCE-TRACE PASS**.
- First-stage 100 kΩ / 1.5 kΩ / 25 µF values: **SOURCE-TRACE PASS**.
- Both tone stacks and 1 MΩ volume/120 pF bright networks: **SOURCE-TRACE PASS** at component/value/function level.
- Second-stage 100 kΩ plate loads and output coupling values: **SOURCE-TRACE PASS**.
- Shared cathode node A, 820 Ω / 25 µF: **SOURCE-TRACE PASS**.
- Exact physical jack lug and pot lug wiring: **OPEN**.
- Full channel pin-to-net terminal closure: **INCOMPLETE**.
- Complete-reference SPICE validation: **NOT RUN**.
