# Cab Sim / Mic Sim rack — electrical architecture R0.1

**Document class:** proposal, not a frozen schematic  
**Board outline:** 60 × 90 mm per card  
**Rack:** 19-inch 2U, external depth 260–270 mm

## 0. Mechanical orientation of 60 × 90 mm cards

For the proposed upright card-row construction, orient every signal PCB with its **60 mm dimension vertical (within the 2U height)** and its **90 mm dimension front-to-back (within the 260–270 mm enclosure depth)**. The PCB planes are parallel to the chassis side walls and the cards are arrayed side-by-side across the rack width. Do not orient the 90 mm dimension vertically: 2U is only 88.9 mm external height and the usable internal height is smaller.

The 8 signal cards plus card guides, connectors and clearance must be checked against the enclosure's measured internal width. The 60 mm card height must also clear the top/bottom rails and ventilation structure. Confirm the exact enclosure drawing before fixing mounting holes, card pitch or edge connectors. The PSU board and transformer compartment have separate mechanical locations and must not consume the signal-card insertion/removal path.

## 0A. Confirmed card count and physical card functions

The base build remains **8 signal cards + 1 separate PSU card**. The two Cab cards are:
- **CAB-FENDER:** one 60 × 90 mm PCB carrying two electrically independent Fender simulations: Twin Reverb 2×12 Jensen C12N and Tweed Bassman 5F6-A 4×10 Jensen P10R.
- **CAB-MARSHALL:** one 60 × 90 mm PCB carrying two electrically independent Marshall cabinet simulations; exact profiles remain OPEN.

The two microphone cards form one shared eight-voicing passive bank:
- **MIC-1:** four independent passive microphone-response networks.
- **MIC-2:** four independent passive microphone-response networks.
- Both MANIP-A and MANIP-B can independently select any one of the eight voicings. The same voicing may be selected simultaneously in both channels.

The two manipulator cards remain independent:
- **MAN-1:** microphone selection, continuous POSITION and ON/OFF-AXIS control for channel A.
- **MAN-2:** microphone selection, continuous POSITION and ON/OFF-AXIS control for channel B.

Proposed physical card row, from input end toward output end (mechanical order only):
| Position | Card | Role |
|---:|---|---|
| 1 | IN-BUF | Input buffer / isolated fan-out |
| 2 | CAB-FENDER | Twin Reverb 2×12 + Tweed Bassman 4×10 |
| 3 | CAB-MARSHALL | Two independent Marshall cabinet profiles |
| 4 | MIC-1 | Four passive mic voicings; shared bank |
| 5 | MIC-2 | Four passive mic voicings; shared bank |
| 6 | MAN-1 | Independent channel A selection and position/axis manipulation |
| 7 | MAN-2 | Independent channel B selection and position/axis manipulation |
| 8 | OUT | Output / level control |

All cards retain the common 60 × 90 mm outline. The signal-card row, guides, connectors and clearance must be checked against the enclosure's measured internal width. The PSU board and transformer compartment have separate mechanical locations and must not consume the signal-card insertion/removal path.

## 1. Signal flow

```text
INPUT JACK(S)
    |
    v
IN-BUF — high input impedance / low output impedance
    |
    +--> isolated feed --> CAB-FENDER: Twin Reverb 2x12 C12N
    |                  -> CAB-FENDER: Tweed Bassman 5F6-A 4x10 P10R
    |
    --> isolated feed --> CAB-MARSHALL: profile 1 / profile 2
                               |
                               v
                    selected Cab response
                               |
                     shared passive MIC bank
                      /                   \
             MAN-1 / channel A       MAN-2 / channel B
             own mic selector       own mic selector
             POSITION continuous    POSITION continuous
             AXIS ON/OFF             AXIS ON/OFF
                      \                   /
                               v
                         OUTPUT / LINE OUT
```

This is a functional overview, not a finalized routing schematic. Each Cab profile is a complete independent circuit with its own input, filter network, feedback path (if active) and output. The two profiles on CAB-FENDER must not share signal/filter nodes. The same applies to CAB-MARSHALL.

MIC-1 and MIC-2 form one shared bank of eight passive microphone-response networks. Two independent selectors, one in each manipulator path, may select any bank entry; both selectors may choose the same microphone simultaneously. The selected passive network must see a defined source impedance and stable load. Break-before-make switching must prevent unintended overlap during selection. Each manipulator then applies its own POSITION and ON/OFF-AXIS shaping; these controls must not be shared between channels.

No summing node may directly join two low-impedance op-amp outputs. Define bypass, simultaneous operation, output selection/summing and phase policy before detailed schematic capture.

## 2. Input buffer (IN-BUF)

Requirements:
- Define input impedance for the intended source range; do not assume every upstream device is a passive guitar pickup.
- Use an RF input network and a DC bias/return path so the input does not float when a plug or upstream selector is disconnected.
- Provide a low-impedance output and separate branch feed resistors or active distribution so switching one branch does not modulate the other.
- Switching should be break-before-make where practical. Each card input must retain a defined DC reference in every switch state.
- Confirm overload margin for the maximum line-level source, not only instrument-level signals.
- Input connector shield/chassis strategy must be defined separately from signal 0 V.

No input impedance or buffer gain is frozen. A unity-gain buffer is the initial test candidate; choose the device only after input noise, input bias current, common-mode range and supply-mode tests.

## 3. Cab Sim cards (CAB-FENDER / CAB-MARSHALL)

Each Cab card contains two complete, electrically independent cabinet/speaker simulations. CAB-FENDER is specified in detail in [CAB_FENDER_2X_SIM_SPEC.md](CAB_FENDER_2X_SIM_SPEC.md):
- CAB-F1: Fender Twin Reverb blackface 2×12, Jensen C12N reference.
- CAB-F2: Fender Tweed Bassman 5F6-A 4×10, Jensen P10R reference.

CAB-MARSHALL also carries two independent profiles; the models and reference transfer curves remain OPEN.

For each profile define:
- low-frequency roll-off/resonance and cabinet-dependent low-mid structure;
- upper-mid presence region and high-frequency roll-off;
- magnitude and phase response under specified source/load impedance;
- level normalization and headroom.

Do not fill in component values from a generic guitar-cab curve. The actual profile curves must be established separately. A profile selector must switch complete, defined networks and must not leave unused filter inputs floating. If active filter stages are used, validate the selected op amp's headroom in both supported supply modes.

On a shared PCB, the two simulator circuits must not share filter components, feedback paths, gain-setting components or signal nodes. Shared power rails and a deliberately designed ground/reference distribution are permitted.

## 4. Microphone cards (MIC-1 / MIC-2)

MIC-1 and MIC-2 form one shared bank of **eight independent passive microphone-response networks, four per card**. These are passive R-C response networks, not eight complete active microphone channels. Both manipulator channels have independent selectors that can access all eight networks; the same network may be selected by both channels at once.

Each network must have a defined source impedance and load impedance. The preferred routing concept is one **2-pole, 8-position, break-before-make selector per manipulator channel**:
- pole 1 routes the common Cab signal to the input of the selected passive MIC network;
- pole 2 routes the selected network output to that manipulator's high-impedance input.

This activates only the network(s) selected by the two channels, rather than connecting all eight passive inputs in parallel. If both selectors choose the same microphone, both pole-1 contacts feed the same filter input from the common low-impedance Cab source and both pole-2 contacts route that one filter output to the two manipulator inputs. The filter must be designed for this worst-case two-input load. If the channels choose different microphones, the Cab source drives two selected filter inputs simultaneously; verify the combined source loading and isolation. The switch contacts and harness capacitance must be included in the loaded-response analysis. This is a proposed topology, not yet a released switch schematic.

The current reference bank is:
- MIC-1: Shure SM57, Sennheiser MD421, AKG D112, Sennheiser e602-II.
- MIC-2: Royer R-121, AKG C414, Electro-Voice RE20, Shure Beta 52A.

The microphone response networks are available to both guitar and bass cabinet profiles; do not hard-code a “guitar-only” or “bass-only” restriction into the routing.

The Mic Sim is electrical response shaping, not a physical microphone. It must not be described as reproducing proximity effect, polar response, off-axis rejection, self-noise or saturation unless those effects are explicitly represented and validated. Microphone POSITION and ON/OFF-AXIS behavior belongs to the two independent manipulator channels, not to duplicated active circuits on the MIC cards.

No component values are frozen until each reference target curve, source impedance, load impedance and required bandwidth are defined.

## 5. Manipulator cards (MANIP-A / MANIP-B)

Each card uses one TL074 quad op amp, unless the detailed channel count proves otherwise. Required functions and control laws are currently unspecified.

For each card:
- provide local 100 nF ceramic bypass directly between each supply pin and 0 V/return, plus local bulk capacitance;
- do not create an independent V_REF divider on either manipulator; distribute the PSU's single buffered V_REF_BUS to both cards;
- use a clearly labelled 3-pin mode header: center pin to the card's signal-reference node, one outer pin to global V_REF_BUS (SINGLE), the other to 0 V (DUAL);
- both cards must be set to the same mode as the PSU. The mode is changed only with all power sources disconnected and capacitors discharged. Verify continuity and polarity on the completed schematic;
- ensure no input is floating when controls/switches change state;
- check TL074 input common-mode and output swing against the actual signal envelope; TL074 is not rail-to-rail.

The exact TL074 suffix/package must be selected by availability, temperature range and manufacturer data. Do not substitute an unverified pin-compatible quad op amp solely because it fits the footprint.

**Single-supply risk:** the legacy TL074 is not rail-to-rail. TI's TL07xx Rev. W datasheet specifies input common-mode lower limits above the negative rail (for the standard non-NS/PS package group, typically VCC− + 4 V; package/device conditions differ). With +12 V / 0 V rails and V_REF ≈ +6 V, a negative-going signal at the TL074 input may have only about 2 V peak of common-mode margin before reaching that limit. The output swing also does not reach either rail. Therefore the 12 V bench mode is not automatically full-level equivalent to ±12 V mode: validate the maximum signal at every TL074 input/output and THD/clipping in both modes. If the measured signal envelope exceeds the verified common-mode/swing limits, reduce/scale the signal, change the stage topology, or explicitly approve a suitable alternative device; do not assume the TL074 will pass.

## 6. Output card (OUT)

Proposed functions:
- branch A/B selection or controlled summing (decision open);
- master level trim/potentiometer;
- final low-impedance line driver;
- output short-circuit/current capability and load stability;
- output DC offset and muting/pop control if needed.

Use explicit isolation/summing resistors for multiple branches. Validate phase compatibility before summing; two independently equalized branches can produce frequency-dependent cancellation.

## 7. Power architecture and 3-pin PSU mode jumper

### 7.1 Rails

The PSU is intended to support two mutually exclusive input environments:
- bench input: regulated external +12 V DC / 0 V;
- rack input: isolated transformer secondary, rectifier and linear regulation to +12 V / 0 V / −12 V.

Do not connect the bench DC input and transformer-derived supply simultaneously. Add a physical interlock or connector arrangement that makes simultaneous connection difficult.

### 7.2 Proposed negative-rail selector

The PSU's 3-pin jumper is provisionally assigned:
- center pin: `V_OPA−` distributed to cards;
- one outer pin: `0 V` (single-supply mode);
- other outer pin: `−12 V` (dual-supply mode).

Thus a shunt from center to 0 V selects single-supply operation; a shunt from center to −12 V selects dual-supply operation. The +12 V rail remains the positive op-amp supply in both modes. The PSU must prevent the unused negative rail from being exposed as a signal reference in single-supply mode. This is a proposed topology and must be checked for all connected boards before release.

The PSU generates one common, buffered V_REF_BUS (nominal +6 V relative to 0 V) for the complete signal system in single-supply mode. Both MANIP cards receive this same bus. Each MANIP card's 3-pin reference jumper selects V_REF_BUS in SINGLE mode or 0 V in DUAL mode; both cards must match the PSU's selected rail mode. The PSU's separate 3-pin negative-rail selector chooses V_OPA− = 0 V (single) or −12 V (dual).

All other cards must use the same signal-reference convention or be AC-coupled/level-shifted deliberately. Do not mix a +6 V-biased card output with a 0 V-centered card input without an explicit coupling/translation stage. The global V_REF_BUS must be buffered and sized for the total bias-network load; verify its stability and load regulation with all cards connected.

### 7.3 Rail generation

Transformer secondary voltage, rectifier topology, regulator type, reservoir capacitance and thermal dissipation remain open until load current is known. A likely rack supply is an isolated dual secondary or center-tapped secondary sized for measured worst-case current, followed by rectification, smoothing and linear regulation. Select the transformer from measured VA and regulator dropout/thermal calculations, not a guess.

The PSU must include:
- fused 230 V AC primary, rated for the selected transformer and inrush;
- insulated mains terminals and strain relief;
- protective-earth bond to chassis at a dedicated mechanical point;
- primary/secondary separation and creepage/clearance appropriate to applicable safety standards;
- secondary fusing or current limiting where justified;
- rail polarity protection and discharge provisions;
- per-card branch distribution and local decoupling;
- no mains voltage routed through signal-card connectors.

The metal screen partition may be bonded to protective chassis earth. It must not contact the transformer body in a way that abrades insulation, nor touch primary/secondary wires. Keep all wiring clear of edges and use grommets/bushings.

## 8. Toroid placement, shielding and thermal design

- Locate the transformer compartment at the rear corner furthest from IN-BUF, MIC-1/MIC-2 passive filter banks, and other high-impedance nodes. Exact side depends on the final connector and airflow layout.
- Use a steel partition and, if needed, a steel cover to form a mechanically closed compartment. Ordinary steel reduces some field coupling but is not a guarantee of zero 50 Hz magnetic leakage.
- Keep the transformer and its leads physically separated from all signal wiring. Twist each secondary pair tightly from transformer to PSU input. Keep primary wiring in a separate route.
- The screen is chassis-bonded; it is not a signal-current return.
- The toroid mounting bolt, washers, top plate and chassis must not form a closed conductive loop around the core. Use the transformer manufacturer's insulated mounting hardware, insulating shoulder washers and a nonconductive barrier as specified by its mounting instructions. Do not bridge the bolt to a conductive top cover around the toroid.
- Verify there is no accidental shorted turn using a mechanical continuity/inspection check before power-up. Do not improvise mounting hardware.
- Ventilation openings must have deburred edges, finger-safe placement and no line-of-sight exposure to live mains parts. Check transformer and regulator temperature at worst-case load and maximum ambient temperature.

## 9. Grounding and interconnect

Use a documented 0 V distribution with a controlled return path. Do not daisy-chain high-current rectifier charging pulses through audio-card ground returns. Keep protective earth bonded directly to chassis; connect signal 0 V to chassis at one intentional point through a documented scheme after hum testing. Cable shields should terminate at the chassis connector entry where practical. Confirm that card mounting hardware cannot unintentionally bridge isolated signal 0 V to chassis at multiple points.

Use keyed connectors and separate pins for +12 V, 0 V, −12 V/V_OPA−, V_REF where required, and signal. Never use a connector pinout that can be reversed without protection.

## 10. Unresolved design inputs

- number and type of inputs/outputs and their nominal/max levels;
- A/B routing, bypass, summing and control law;
- exact CAB-MARSHALL cabinet profiles and target curves;
- source-based magnitude targets and realizable phase approximations for both CAB-FENDER profiles, following TARGET_DATA_METHOD.md;
- exact eight microphone response targets and their source/load impedances;
- MIC selection matrix implementation and proof that simultaneous same-mic selection does not alter loading;
- POSITION control law and ON-AXIS/OFF-AXIS transfer targets for each independent manipulator;
- trim range and nominal gain structure;
- bench power connector and allowable input tolerance;
- transformer VA/secondary voltage and current budget;
- connector, potentiometer, switch and enclosure mechanical drawings.
