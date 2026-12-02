# AB763 C-FD tremolo and channel-mixer trace — R1.20

**Date:** 2026-12-02  
**Repository:** `miloszcichecki/Cucumber---peeling`, branch `main`  
**Primary source:** C-FD AB763 schematic/layout  
https://schematicheaven.net/fenderamps/twin_reverb_ab763_schem.pdf  
https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf  
**Independent topology cross-check:** https://circuitcodex.com/amps/ab763-twin/

## 1. Tube and control allocation

- V5 = 12AX7 dual triode.
- V5A = phase-shift oscillator.
- V5B = optocoupler lamp driver.
- SPEED control: **3 MΩ-RA**.
- INTENSITY control: **50 kΩ-RA**.
- Tremolo pedal/footswitch connection is part of the factory circuit.
- V5 high-voltage supply is from node B (+458 V), not the preamp D (+410 V) rail.

Use the standard 12AX7 pin convention:
- V5A: plate 1, grid 2, cathode 3;
- V5B: plate 6, grid 7, cathode 8;
- heater 4, 5, 9.

Exact component-to-pin terminals must be captured in the final socket ledger.

## 2. V5A phase-shift oscillator

The factory drawing and independent topology cross-check show a three-section phase-shift feedback network with:
- V5A plate load: **220 kΩ** to node B (+458 V);
- V5A cathode resistor: **2.7 kΩ**;
- plate-to-Speed network coupling capacitor: **0.02 µF**;
- SPEED potentiometer: **3 MΩ-RA**;
- **100 kΩ** reference leg in the Speed network;
- two further phase-shift capacitors: **0.01 µF** each;
- **1 MΩ** resistors at the intermediate and grid-side oscillator nodes;
- footswitch connection at the oscillator return junction;
- **2.2 MΩ** return from the footswitch/oscillator junction to the bias-supply filter reference.

Do not simplify the oscillator to a low-frequency sine source in the canonical reference. It is a self-running nonlinear tube oscillator with grid-leak/detection behaviour and switching-dependent startup/stop conditions.

## 3. V5B optocoupler lamp driver

V5B grid is driven from the oscillator's intermediate phase-shift node. The second triode drives the neon lamp inside the factory optocoupler/roach assembly.

The circuit includes:
- V5B plate/lamp-drive path supplied from node B (+458 V) through a **100 kΩ** feed;
- a **10 MΩ** bleeder associated with the plate/lamp-drive node;
- the neon lamp and photoresistor are optically coupled but electrically isolated;
- the LDR is connected in the Intensity-control network, not directly in series with the audio path.

The original optocoupler's exact lamp strike/extinction voltage, LDR dark/light resistance, response time, memory and production spread need a documented device model or measured characterization. Do not substitute an ideal voltage-controlled resistor without retaining these dynamic limits in the model.

## 4. Intensity and Vibrato-channel modulation point

The 50 kΩ-RA INTENSITY control is connected to the V4B mix-driver output after its **0.1 µF** coupling capacitor and before the Vibrato-channel **220 kΩ** mixing resistor.

The optocoupler photoresistor shunts the Intensity control wiper toward ground. Thus:
- the tremolo modulates the Vibrato-channel signal level entering the common mixer;
- the Normal-channel 220 kΩ mix branch remains independent of the LDR;
- the modulation depth depends on Intensity-pot setting and the LDR's instantaneous resistance;
- the LDR is part of the signal loading and must be present in the complete factory reference.

Do not put the LDR at the V6 PI input or in series with both channel mix branches; that would be a different topology.

## 5. Channel mixer and PI input

- Normal V1B output: **0.047 µF** coupling → **220 kΩ** Normal mixing resistor.
- Vibrato V4B mix-driver output: **0.1 µF** coupling → Intensity/LDR network → **220 kΩ** Vibrato mixing resistor.
- The two 220 kΩ channel branches meet at the common mixer node.
- The common mixer node feeds the V6 PI input through **0.001 µF**.

The reverb-return signal is mixed into V4B before the Vibrato channel's Intensity control and 220 kΩ mixing resistor. The Normal channel bypasses the reverb and tremolo networks.

## 6. Functional net map

`V5A plate → 0.02 µF → 3 MΩ Speed/100 kΩ reference → 0.01 µF → phase node → 0.01 µF → V5A grid`

The oscillator return includes the 1 MΩ references, footswitch junction and 2.2 MΩ return to the bias-filter reference.

`V5A phase node → V5B grid → neon lamp driver → optocoupler lamp`

Optical control:
`optocoupler LDR → shunt from Intensity wiper to ground`

Audio:
`V4B plate → 0.1 µF → 50 kΩ-RA Intensity network → 220 kΩ Vibrato mixer branch`

Mixer:
`Normal 0.047 µF / 220 kΩ branch + Vibrato Intensity / 220 kΩ branch → common mix node → 0.001 µF → V6 PI input`

## 7. Modelling requirements

1. Preserve the oscillator as a nonlinear time-domain circuit; a fixed sine source is only a temporary test stimulus.
2. Model the neon lamp strike/extinction and the LDR response separately.
3. Include dark and illuminated LDR resistance limits, response time and production spread.
4. Include the 50 kΩ-RA Intensity pot and its loading on V4B output.
5. Include the footswitch open/closed states and startup behaviour.
6. Keep the oscillator supply at node B (+458 V), distinct from the preamp node D (+410 V).
7. Measure the modulation at the Vibrato mixer branch and verify that the Normal branch is not directly modulated.

## 8. Status

- V5 12AX7 oscillator / lamp-driver allocation: **SOURCE-TRACE PASS**.
- 3 MΩ-RA Speed and 50 kΩ-RA Intensity controls: **SOURCE-TRACE PASS**.
- Oscillator 220 kΩ / 2.7 kΩ / 0.02 µF / 0.01 µF / 1 MΩ / 2.2 MΩ component topology: **SOURCE-TRACE PASS** at value/function level.
- Optocoupler lamp/LDR signal-control placement: **SOURCE-TRACE PASS**.
- Node B (+458 V) oscillator/driver supply allocation: **SOURCE-TRACE PASS**.
- Vibrato-only modulation branch and common 220 kΩ mixer: **SOURCE-TRACE PASS**.
- Exact V5 pin-to-component endpoint map and footswitch lug wiring: **OPEN**.
- Specific roach part/model and lamp/LDR dynamic parameters: **OPEN**.
- Full nonlinear tremolo SPICE transient/startup validation: **NOT RUN**.
