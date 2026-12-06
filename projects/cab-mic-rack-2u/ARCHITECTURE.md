# Cab Sim / Mic Sim rack — electrical architecture R0.1

**Document class:** proposal, not a frozen schematic  
**Board outline:** 60 × 90 mm per card  
**Rack:** 19-inch 2U, external depth 260–270 mm

## 0. Mechanical orientation of 60 × 90 mm cards

For the proposed upright card-row construction, orient every signal PCB with its **60 mm dimension vertical (within the 2U height)** and its **90 mm dimension front-to-back (within the 260–270 mm enclosure depth)**. The PCB planes are parallel to the chassis side walls and the cards are arrayed side-by-side across the rack width. Do not orient the 90 mm dimension vertically: 2U is only 88.9 mm external height and the usable internal height is smaller.

The 8 signal cards plus card guides, connectors and clearance must be checked against the enclosure's measured internal width. The 60 mm card height must also clear the top/bottom rails and ventilation structure. Confirm the exact enclosure drawing before fixing mounting holes, card pitch or edge connectors. The PSU board and transformer compartment have separate mechanical locations and must not consume the signal-card insertion/removal path.

## 0A. Confirmed card count and proposed physical card order

The agreed base build is **8 signal cards + 1 separate PSU card**. The optional expansion adds two Cab Sim cards, so the expanded build is **10 signal cards + 1 PSU card**. All boards use the common 60 × 90 mm outline.

Proposed physical order along the signal-card row, from the input end toward the output end (mechanical order only; it does not prescribe a serial signal path):

| Position | Card | Role |
|---:|---|---|
| 1 | IN-BUF | Input buffer / isolated fan-out |
| 2–3 | CAB-1 / CAB-2 | Base Cab Sim channels |
| 4–5 | CAB-3 / CAB-4 | Optional expansion; omit in base build |
| 6 | MIC-A | Two selectable conventional microphone voicings on one card (proposed allocation) |
| 7 | MAN-1 | TL074 manipulator |
| 8 | MAN-2 | TL074 manipulator; adjacent to MAN-1 |
| 9 | MIC-RIBBON | Dedicated ribbon-microphone voicing card |
| 10 | OUT | Output / level control |

This card-function split is a provisional interpretation of the requested arrangement: one Mic card carries two conventional mic emulations; the second is dedicated to ribbon voicing. Confirm the exact microphone count, selectable voicings and control allocation before the detailed schematic. In the base build the optional CAB-3/CAB-4 positions remain empty or are occupied by mechanically safe blanking plates; do not move high-impedance Mic cards into the transformer compartment.

The order above is a mechanical proposal. The signal routing matrix must be separately defined so that the two conventional mic voicings and ribbon voicing can be selected/routed without unintentionally cascading or summing outputs.

## 1. Signal flow

```text
INPUT JACK(S)
    │
    ▼
IN-BUF — high input impedance / low output impedance
    │
    ├── branch A: defined source resistor + selector ── CAB-A ── MIC-A ── MANIP-A ──┐
    │                                                                              │
    └── branch B: defined source resistor + selector ── CAB-B ── MIC-B ── MANIP-B ──┤
                                                                                   ▼
                                                                         OUTPUT CARD
                                                                  A/B select or controlled sum
                                                                  master level / output buffer
                                                                                   │
                                                                             LINE OUTPUT
```

This is the R0.1 routing proposal only. The following must be decided before the detailed schematics: whether A/B operate simultaneously, whether both branches are summed or selected, whether each branch has bypass, whether the Cab and Mic cards are cascaded in a fixed order, and whether the manipulator is pre/post-EQ gain, mix, pan or another defined function. No summing node may directly join two low-impedance op-amp outputs.

## 2. Input buffer (IN-BUF)

Requirements:
- Define input impedance for the intended source range; do not assume every upstream device is a passive guitar pickup.
- Use an RF input network and a DC bias/return path so the input does not float when a plug or upstream selector is disconnected.
- Provide a low-impedance output and separate branch feed resistors or active distribution so switching one branch does not modulate the other.
- Switching should be break-before-make where practical. Each card input must retain a defined DC reference in every switch state.
- Confirm overload margin for the maximum line-level source, not only instrument-level signals.
- Input connector shield/chassis strategy must be defined separately from signal 0 V.

No input impedance or buffer gain is frozen. A unity-gain buffer is the initial test candidate; choose the device only after input noise, input bias current, common-mode range and supply-mode tests.

## 3. Cab Sim cards (CAB-A / CAB-B)

Each card is an analog transfer network with explicit target data:
- low-frequency roll-off / resonance and cabinet-dependent low-mid structure;
- upper-mid presence region and high-frequency roll-off;
- magnitude and phase response under the specified source and load impedance;
- level normalization and headroom.

Do not fill in component values from a generic guitar-cab curve. The actual cabinet profiles, measurement/reference curves and control ranges are not specified in this request. A profile selector must switch complete, defined networks and must not leave unused filter inputs floating. If active filter stages are used, validate TL074 or other op-amp headroom in both supply modes.

## 4. Microphone cards (MIC-A / MIC-B)

The Mic Sim is electrical response shaping, not a physical microphone. It must not be described as reproducing proximity effect, polar response, off-axis rejection, self-noise or saturation unless those effects are explicitly represented and validated.

At least one Mic card shall include a ribbon-microphone voicing option:
- a declared low-frequency proximity/weight contour only if the intended reference requires it;
- a smooth high-frequency response and controlled upper-mid shaping based on a named reference microphone/measurement;
- a dedicated level trim to compensate for the chosen sensitivity/gain target;
- no claim of actual ribbon transducer sensitivity or transformer saturation without a corresponding model.

The ribbon mode is an EQ/gain preset. The trim range and noise/headroom trade-off must be measured. Place trim after the response-shaping stage unless the final noise analysis justifies another position. Keep the high-impedance input node physically short.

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

- Locate the transformer compartment at the rear corner furthest from IN-BUF, MIC-A/MIC-B (especially ribbon voicing), and other high-impedance nodes. Exact side depends on the final connector and airflow layout.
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

- total PCB count (8 including PSU or 8 signal + PSU);
- number and type of inputs/outputs and their nominal/max levels;
- A/B routing, bypass, summing and control law;
- exact Cab profiles and target curves;
- exact microphone references and ribbon target curve;
- trim range and nominal gain structure;
- bench power connector and allowable input tolerance;
- transformer VA/secondary voltage and current budget;
- connector, potentiometer, switch and enclosure mechanical drawings.
