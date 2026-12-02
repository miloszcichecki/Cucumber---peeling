# AB763 C-FD reverb subsystem trace — R1.19

**Date:** 2026-12-02  
**Repository:** `miloszcichecki/Cucumber---peeling`, branch `main`  
**Primary source:** C-FD AB763 schematic/layout  
https://schematicheaven.net/fenderamps/twin_reverb_ab763_schem.pdf  
https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf  
**Independent topology cross-check:** https://circuitcodex.com/amps/ab763-twin/

## 1. Functional tube allocation

- V3 = 12AT7 reverb driver. Both triode sections are used in parallel for the driver.
- V4A = 7025 reverb recovery.
- V4B = 7025 dry/reverb mix-driver.
- V4A and V4B share the factory boxed cathode node **E** (one 820 Ω / 25 µF network).

Do not treat V4A and V4B as independent cathode-biased stages.

## 2. Reverb send and driver V3

The Vibrato-channel second-stage output node feeds two distinct branches:
- the dry signal path toward V4B through 3.3 MΩ (with 10 pF across it);
- the reverb send through a **500 pF** coupling capacitor to the V3 driver input.

V3 driver details from the factory drawing and independent topology cross-check:
- both 12AT7 triodes are paralleled as the reverb power driver;
- shared grid feed with a **1 MΩ** grid-leak/reference resistor;
- shared cathode network: **2.2 kΩ** and **25 µF / 25 V** bypass;
- plate/drive path feeds factory reverb transformer **TR4 125A20B**;
- TR4 secondary drives the external spring tank input.

The transformer part number is the domestic/reference C-FD value. Export-model qualification for TR1 does not change TR4's 125A20B identification in the drawing.

## 3. Tank interface

The factory drawing shows separate REVERB INPUT and REVERB OUTPUT connections to the external reverb unit. The tank is outside the chassis and must be represented as a separate subsystem, not replaced by a short circuit or an arbitrary resistor.

The electrical reference must preserve:
- TR4 primary loading by the paralleled V3 driver;
- TR4 secondary source impedance and tank input interface;
- tank output impedance and return cable/interface;
- the loading at V4A recovery grid.

Exact tank model/type, input/output impedance, decay, bandwidth, spring count and transfer function remain model-data tasks. The schematic's connection labels do not establish a unique tank production model.

## 4. Recovery V4A

- Tank output feeds the V4A grid through the reverb return network.
- The tank-return grid feed includes a **220 kΩ** element.
- V4A plate load: **100 kΩ** to node D (+410 V).
- V4A cathode joins V4B cathode at factory node **E**.
- Shared node E uses one **820 Ω / 25 µF** cathode network.
- V4A output is AC-coupled through **0.003 µF** toward the Reverb level control/mix return.

## 5. Reverb level and mix-driver return

- Reverb control: **100 kΩ-L**.
- Reverb return is fed through **470 kΩ** to the V4B mix-driver grid.
- This 470 kΩ return is electrically distinct from the 500 pF send coupling branch.
- V4B also receives the dry Vibrato signal through 3.3 MΩ, with 10 pF in parallel as the high-frequency compensation/bypass path.
- V4B grid has a **220 kΩ** reference/leak to ground.
- V4B plate load: **100 kΩ** to node D (+410 V).
- V4B cathode is shared with V4A at node E.
- V4B output is coupled through **0.1 µF** to the tremolo Intensity/mix network.

Do not omit the 470 kΩ return feed when building a dry-only comparison: it loads the V4B grid even when the tank signal is zero.

## 6. Reverb path net map (functional)

`V2B plate → 0.02 µF → Vibrato dry node`

Branches:
- `Vibrato dry node → 500 pF → V3A/V3B grids (parallel)`
- `Vibrato dry node → 3.3 MΩ || 10 pF → V4B grid`

Driver:
- `V3A || V3B → TR4 primary → TR4 secondary → REVERB INPUT → spring tank`

Return:
- `spring tank output → REVERB OUTPUT → 220 kΩ → V4A grid`
- `V4A plate → 0.003 µF → 100 kΩ-L Reverb control → 470 kΩ → V4B grid`
- `V4A cathode + V4B cathode → shared node E (820 Ω || 25 µF to ground)`
- `V4B plate → 0.1 µF → Intensity/mix network`

This functional map still needs terminal-level confirmation of the exact Reverb pot lug and tank jack contact wiring.

## 7. Source and model uncertainties

- TR4 winding turns ratio, winding resistance, leakage and magnetising inductance require a credible model or measured data.
- Tank make/model is not uniquely established by the schematic. Preserve the external interface and use a clearly labelled measured/behavioural tank model.
- Reverb control lug numbering and switched foot-pedal contact details require layout/jack-lug transcription.
- V3 triode-parallel grid/plate/cathode pin endpoints must be listed individually in the canonical netlist even though the sections share nodes.

## 8. Status

- V3 12AT7 driver and V4A/V4B 7025 functions: **SOURCE-TRACE PASS**.
- 500 pF reverb-send branch: **SOURCE-TRACE PASS**.
- V3 parallel-triode driver and 2.2 kΩ / 25 µF cathode network: **SOURCE-TRACE PASS** at topology/value level.
- TR4 125A20B identity: **SOURCE-TRACE PASS**.
- Separate tank input/output interfaces: **SOURCE-TRACE PASS**.
- V4A 220 kΩ return feed, 100 kΩ plate load and 0.003 µF coupling: **SOURCE-TRACE PASS**.
- V4B 470 kΩ reverb-return feed, 3.3 MΩ || 10 pF dry feed, 220 kΩ grid reference and 0.1 µF output: **SOURCE-TRACE PASS**.
- Shared cathode node E (820 Ω / 25 µF): **SOURCE-TRACE PASS**.
- Tank model, transformer winding model, exact pot/jack lug wiring: **OPEN**.
- Complete reverb SPICE validation: **NOT RUN**.
