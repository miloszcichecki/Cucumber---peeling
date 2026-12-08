# Mainboard 1 — input stages, front-panel controls and interconnect R3.53

**Branch:** `work/cab-mainboard1-inputs-panel-harness-r3.53`  
**Status:** architecture addendum; not yet a released electrical schematic or PCB  
**Scope:** add the agreed LINE / INSTRUMENT input architecture and off-PCB mechanical control wiring without changing any CAB filter, CAB reference level, or power-rail assumption.

## 1. Binding design decisions

- All user-operated controls are mounted on the front panel, not soldered directly to a signal PCB.
- Mechanical switches, rotary selectors, potentiometers and jack switching contacts connect to PCBs through keyed, latching wire-to-board connectors.
- LINE and INSTRUMENT each have one dedicated input-conditioning stage. Both stages may remain powered and process signal simultaneously.
- Each input stage first performs its own level matching/conditioning. Only after that, a front-panel mechanical LINE / INSTRUMENT selector chooses between the already-matched LINE_PREP and INST_PREP signals. It is upstream of the common downstream Mainboard 1 buffer / CAB distribution driver.
- The common input driver distributes the selected source to all eight CAB signal paths simultaneously. CAB filtering, reference levels and power assumptions are unchanged.
- The eight-position CAB selector is a panel-mounted mechanical selector. Its eight throws receive the eight CAB outputs from Mainboard 1; its common contact sends the selected CAB hot signal **directly to Mainboard 2**.
- The selected CAB hot signal does **not** return to Mainboard 1 at any point. There is no loopback, intermediate Mainboard 1 connector, or second pass through Mainboard 1 after the selector.
- Mainboard 1 ↔ Mainboard 2 power/reference interconnect is four conductors: +12 V, 0 V, −12 V and audio ground. The selected audio hot is a separate signal lead from the selector harness to Mainboard 2. A five-way combined connector is optional only if a mechanically suitable keyed/latching part is selected; it is not an electrical requirement.

## 2. LINE input connector selection

Rear panel:
- one balanced XLR LINE input (pin 2 hot, pin 3 cold, pin 1 shield/chassis);
- one 6.3 mm LINE jack accepting balanced TRS or unbalanced TS.

Front panel:
- one 6.3 mm LINE jack with priority over both rear LINE connectors.

Routing:
1. The rear XLR and rear 6.3 mm jack are alternative sources selected by a front-panel mechanical XLR/JACK selector.
2. Inserting a plug into the front LINE jack mechanically overrides/disconnects the rear-source path before the single LINE input-conditioning stage.
3. Only one selected LINE source reaches the LINE input stage at a time; the XLR and jack inputs must never be hard-paralleled.
4. The balanced receiver / desymmetrizer and unbalanced TS handling are part of the one LINE input stage. Connector selection occurs before this stage; do not duplicate the electronic LINE preamp for each connector.
5. XLR pin 1 and connector shells follow the chassis/shield bonding plan; they are not casually merged into the audio signal return. TRS tip/ring carry the differential pair; TS operation is handled by a defined unbalanced input configuration.

The exact jack contact wiring, selector pole count and any relay requirement are to be resolved from the chosen physical jack and switch datasheets. Prefer passive mechanical contacts; do not introduce electronic source switching without approval.

## 3. INSTRUMENT input connector selection

Rear panel:
- one 6.3 mm TS INSTRUMENT input.

Front panel:
- one 6.3 mm TS INSTRUMENT input with mechanical priority.

Inserting a front-panel instrument plug disconnects the rear instrument jack using the switched contacts of the front jack. Only one source reaches the single high-impedance INSTRUMENT input-conditioning stage. No duplicate front/rear instrument preamps are required.

## 4. Input-stage and common signal path

```text
REAR XLR LINE ----\
                   >-- panel XLR/JACK selector --\
REAR JACK LINE ---/                               \
                                                   >-- FRONT LINE JACK PRIORITY
FRONT LINE JACK ----------------------------------/          |
                                                              v
                                                    ONE LINE INPUT STAGE
                                                    balanced receiver /
                                                    TS handling / level set
                                                              |
                                                              | LINE_PREP

REAR INSTRUMENT JACK --\
                         >-- FRONT INSTRUMENT JACK PRIORITY
FRONT INSTRUMENT JACK -/              |
                                      v
                            ONE INSTRUMENT INPUT STAGE
                            high-Z / level set
                                      |
                                      | INST_PREP

LINE_PREP ----------------------\
                                 >-- PANEL LINE / INSTRUMENT SELECTOR
INST_PREP (LEVEL-MATCHED) ------/                 |
                                                  v
                                       COMMON BUFFER / CAB DRIVER
                                                  |
                         +------------------------+-----------------------+
                         |                        |                       |
                       CAB 1                    CAB 2                  CAB 8
                         |                        |                       |
                       output                   output                  output
                         \________________________|_______________________/
                                                  |
                                      PANEL 1-of-8 CAB SELECTOR
                                                  |
                                      selected CAB hot signal
                                                  |
                                      directly to Mainboard 2
```

The LINE and INSTRUMENT stages must be designed for the actual maximum source levels and loads. Their output levels and impedances must be normalized so the LINE / INSTRUMENT selector does not create an unintended loudness jump or change the loading of the selected branch. The gain/attenuation values are **OPEN** until nominal and maximum input levels, clipping margin and output target are documented. Do not invent component values at this architecture stage.

## 5. Front-panel selector harnesses

No front-panel switch, rotary selector or potentiometer is placed on Mainboard 1 or Mainboard 2.

### 5.1 CAB 1-of-8 selector

**Unambiguous wiring topology:** Mainboard 1 J-CABSEL (8 pins) → eight selector throws. Selector common → shielded lead → Mainboard 2 J-CAB-IN. There is no common-output/return conductor in J-CABSEL and no selected-audio trace or connector on Mainboard 1.

- One mechanical 1-pole, 8-position, break-before-make selector is the initial topology candidate for the unbalanced CAB hot path.
- Eight CAB output hot conductors run from Mainboard 1 to the eight selector throws through a keyed, latching **8-way harness connector at Mainboard 1**.
- The selector common contact sends the selected hot signal on a separate shielded lead **directly to a connector at Mainboard 2**. It does not return to Mainboard 1, does not enter a Mainboard 1 connector, and is not included in the Mainboard 1-to-selector harness.
- The audio reference is the designated audio-ground conductor; do not switch or daisy-chain power 0 V as a substitute for the signal return.
- The Mainboard 1-to-selector harness connector carries the eight CAB hot outputs only (eight signal conductors). It does **not** carry the selector common output back to Mainboard 1. The selector common uses a separate shielded lead routed directly to a connector at Mainboard 2. The selector's signal reference is provided by the dedicated audio-ground conductor in the Mainboard 1 ↔ Mainboard 2 interconnect; the coax/shield termination is finalized with the grounding plan.
- Selector contact resistance, break-before-make behavior, insulation and voltage/current ratings must be checked against the selected switch datasheet. The selector remains a mechanical panel component.

### 5.2 LINE / INSTRUMENT selector

- Panel-mounted mechanical selector placed **after each input stage's level-matching/conditioning section** and before the common downstream Mainboard 1 circuitry.
- Routes the already level-matched LINE_PREP or INST_PREP signal to the common buffer / CAB distribution driver.
- Selector poles and grounding arrangement are not frozen until the single-ended/differential boundaries and shield strategy are drawn at pin level.
- Both input stages remain powered; the selector chooses the signal path only.

### 5.3 Rear LINE XLR/JACK selector

- Panel-mounted mechanical source selector for the two rear LINE connectors.
- Must switch the required signal conductors without shorting the balanced pair or tying connector shields into the signal path.
- Exact pole count and contact sequence are pending the selected switch datasheet and the final balanced receiver topology.

### 5.4 Jack priority contacts

- Front LINE jack mechanically overrides the rear LINE source-selection path.
- Front INSTRUMENT jack mechanically overrides the rear INSTRUMENT jack.
- Use switched contacts with a defined unconnected-state bias/termination so the input stage never floats.
- Verify contact state with a continuity table for plug absent / plug inserted; do not infer switching behavior from a generic jack symbol.

## 6. Mainboard 1 ↔ Mainboard 2 interconnect

Four-conductor board-to-board harness:
1. +12 V
2. 0 V power return
3. −12 V
4. audio ground / signal reference

Selected CAB hot:
- separate shielded lead from the CAB selector common contact directly to a dedicated Mainboard 2 input connector;
- this is a one-way signal path from the panel selector to Mainboard 2, not a return path to Mainboard 1;
- the selector common output must not be routed through any Mainboard 1 connector or PCB pad;
- referenced to the designated audio-ground conductor;
- does not pass through any Mainboard 1 PCB input or output node after selection.

A combined five-way board-to-board connector is optional only for the four supply/reference conductors plus a separate signal conductor if the physical arrangement genuinely benefits from it. The selected CAB hot remains wired from the panel selector directly to Mainboard 2 and never returns to Mainboard 1. Keep the audio lead physically separated from switching supply/rectifier wiring and high-current returns.

Do not assume that “audio ground” and chassis/PE are interchangeable. The signal-ground-to-chassis bond remains a single intentional system-level decision. The four-conductor interconnect must follow the approved grounding plan and must not create a second chassis bond through panel hardware.

## 7. Connector and PCB implementation requirements

- Use keyed, locking wire-to-board connectors for panel harnesses and board interconnects; avoid friction-only unkeyed headers for power.
- Choose connector families only after pitch, current rating, mating availability, wire gauge, crimp-tool cost and mounting orientation are checked. Do not lock an exact part number yet.
- Provide PCB footprints and silkscreen pin-1 / connector function labels for every harness.
- Provide strain relief and cable tie points; do not let selector harness weight load PCB solder joints.
- Keep low-level LINE/INSTRUMENT input wiring away from toroid, mains primary wiring and rectifier charging loops.
- Keep the audio-ground path deliberate; do not route high-current rail return through the input jack or selector ground.
- All controls remain panel-mounted and cable-connected. PCB-mounted test points and internal configuration jumpers are not front-panel controls.

## 8. Explicitly unchanged items

This addendum does not change:
- any CAB-FENDER Twin or Bassman filter topology or component value;
- CAB module reference levels or normalization;
- CAB module input/output loading assumptions already established in their own validation records;
- the existing ±12 V rack power assumption or shared PSU architecture;
- separation of CAB filtering from microphone response / position / axis processing.

## 9. Open engineering checks before schematic/PCB release

1. Confirm nominal and maximum LINE input levels for XLR, balanced TRS and unbalanced TS.
2. Confirm nominal and maximum INSTRUMENT input level and required input impedance.
3. Calculate LINE receiver gain/attenuation and INSTRUMENT gain so both selected outputs are level-matched with adequate headroom.
4. Select exact input op-amp / receiver parts compatible with the existing ±12 V supply and THT/DIP constraint; verify models, common-mode range, output swing, noise and stability.
5. Select actual switched jack models and make continuity tables for every insertion state.
6. Select actual mechanical switches and confirm pole count, break-before-make behavior, contact resistance and panel mounting.
7. Select keyed/latching harness connectors and finalize pinouts, wire gauge and cable lengths.
8. Verify CAB selector harness routing and selected-hot path directly into Mainboard 2.
9. Update the Mainboard 1 schematic and connector schedule; run ERC/DRC after capture.
10. Validate crosstalk, switching pops, hum pickup, ground loops and worst-case signal headroom on a prototype.

**Release state:** architecture decisions recorded; component-level schematic, connector part numbers, PCB layout and electrical validation remain NOT DONE. Do not treat this document as fabrication-ready.
