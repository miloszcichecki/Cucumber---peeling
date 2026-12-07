# MICROPHONE SIMULATOR SYSTEM — SM57 + MD 421 CONCEPT R0.5

Date: 2026-12-07
Status: staged operating plan confirmed by user; circuit design, signal levels, connectors and PCB layouts remain to be developed and validated.

## 1. Overall system and staged use

The microphone simulator is a modular system downstream of the Twin/Bassman cabinet simulator. Microphone modelling, position/axis manipulation, and output blend/master/monitor functions are separate functional modules/cards.

The user's priority is to get a useful working system early, then expand it without redesigning the first hardware.

### Stage 1 — first usable system

- One selected cabinet simulation: Fender Twin or Bassman.
- One selected microphone model: Shure SM57 or Sennheiser MD 421.
- One set of position/axis manipulators.
- One active microphone-processing path and one usable output, initially designated MIC 1 OUT.
- The system must already have the required power/interface provisions and be practical to power up, test and use as an instrument-processing device.
- The first microphone card may contain the circuitry/layout provisions for a second channel, but the second path need not be populated or enabled in Stage 1.
- With only one manipulator set, only one microphone path is active and controlled at a time. Do not claim simultaneous dual-mic operation in Stage 1.

### Stage 2 — second microphone channel

- Add/populate a second independent microphone-processing path, MIC 2.
- Add a second independent set of position/axis manipulators.
- Both mic paths receive the selected cabinet signal through a suitable high-impedance/buffered fan-out.
- Each path independently selects SM57 or MD 421 and has independent position/axis control.
- All combinations must be possible: SM57+SM57, SM57+MD421, MD421+SM57, MD421+MD421.
- Provide separate MIC 1 OUT and MIC 2 OUT.
- Stage 2 must not require redesigning or compromising the working Stage 1 path.

### Stage 3 — blend/master/monitor module

A separate downstream module receives MIC 1 and MIC 2 and provides:
- blend/pan control for their relative contribution;
- SUM OUT with its own independent output-level control;
- MONITOR OUT carrying the blended signal, with its own independent output-level control;
- independent output-level controls for MIC 1 OUT and MIC 2 OUT.

The output module may be developed while Stage 1 is in use, but it is not required for the first usable mono chain.

## 2. First microphone simulation card — design target

- Model the SM57 and MD 421 frequency responses with practical analog filter networks.
- Stage 1 implements one active selectable mic model path, with SM57/MD421 selection.
- Design the PCB, connector arrangement and power distribution with reserved capacity/interfaces for a second independent path.
- The second path should be duplicable/populatable without changing the first path's topology or loading.
- Do not passively connect two signal paths or use one channel's controls to load the other.
- Initial output is MIC 1 OUT. Provide a defined expansion interface/footprint or documented connector provision for MIC 2 OUT; exact implementation depends on physical layout and connector choice.
- Do not add blend/pan, SUM or MONITOR circuits to the microphone-simulation card.

## 3. Position and axis control cards

Position and axis/angle are distinct physical-model parameters.

- Position/axis manipulation is implemented on separate card(s), not silently integrated into the microphone-model card.
- Stage 1: one manipulator set controls the single active MIC 1 path.
- Stage 2: add a second independent manipulator set for MIC 2.
- Reserve a modular control interface so the second set can be added without redesigning the mic audio path.
- Exact position scale, axis range/control law, continuous/stepped implementation, and distance/proximity behaviour remain to be engineered from source data.
- Distance/proximity, if modelled, is a third parameter and must not be conflated with speaker-surface position or off-axis angle.

## 4. Separate BLEND / MASTER / MONITOR output module

This is a distinct downstream module, intended for the dual-microphone stage. It receives MIC 1 OUT and MIC 2 OUT and provides four independently level-controlled output branches:

- MIC 1 OUT: its own level control.
- MIC 2 OUT: its own level control.
- SUM OUT: blend/pan control sets relative contribution of MIC 1 and MIC 2; SUM has its own independent output-level control.
- MONITOR OUT: carries the blended signal and has its own independent monitor-level control.

**Critical independence requirement:** changing the level of any one physical output must not change the signal level or blend ratio at any other output.

Examples:
- Turning down MIC 1 OUT must not change MIC 1's contribution to SUM or MONITOR.
- Turning down MIC 2 OUT must not change MIC 2's contribution to SUM or MONITOR.
- Turning down SUM OUT must not change MONITOR OUT.
- Turning down MONITOR OUT must not change SUM OUT or either individual mic output.

Implementation requirement: split/buffer MIC 1 and MIC 2 into independent branches before the individual output attenuators. The blend network receives its own buffered feeds, not the already attenuated physical MIC output nodes. SUM and MONITOR each have separate output buffers and independent level controls after the common blend signal (or an equivalent topology validated to provide the same independence). Never passively tie outputs together.

Required workflows:
- Record MIC 1 and MIC 2 separately while monitoring the blended mix.
- Record SUM while monitoring the same blended mix.
- Record MIC 1, MIC 2 and SUM simultaneously if the recorder has enough inputs, with MONITOR independently adjustable.

The blend law (constant-voltage or constant-power) and centre behaviour must be selected and validated during circuit design.

## 5. Electrical and physical boundaries

- Microphone simulation, position/axis control, and blend/master/monitor are separate functional modules.
- Common intended supply: +12 V / PWR_0V / -12 V, subject to headroom, noise, grounding and stability validation.
- PSU PCB is out of scope; define the required rails and current budget so the system can be powered from an external suitable supply.
- Cabinet simulator card remains unchanged; its selected output feeds the microphone system.
- Card outline, connectors, signal reference/grounding, control voltage ranges and pinouts remain to be designed and verified. Do not invent fabrication-ready mechanical details.

## 6. Modelling and validation requirements

For SM57 and MD 421:
- Obtain trustworthy published frequency-response and polar/off-axis data.
- Digitize/approximate curves at a sensible number of meaningful angles; do not imply precision beyond source data.
- Develop practical analog filter/control stages and validate frequency response with SPICE AC sweeps.
- Validate model selection, channel matching, level/headroom on ±12 V, noise, control interaction and stability.
- Validate position/axis processing separately and then in combination with each microphone model.
- Validate output independence by changing each output level control and confirming all other output signals remain unchanged within a defined tolerance, under representative output loads.
- Validate blend law, SUM and MONITOR matching, clipping margin and simultaneous loading/recording cases.
- No microphone preamp, room simulation, power-amp modelling or speaker-power-stage modelling unless separately approved.

## 7. Engineering decisions still open

- Exact position coordinate and range.
- Axis range and control law.
- Whether distance/proximity is included in the first position/axis implementation.
- Continuous versus stepped controls.
- Analog implementation and selector topology for SM57/MD421.
- Nominal and maximum signal levels, output impedance and permitted external load.
- Second-channel duplication and connector details.
- Blend law and centre behaviour.
- Inter-card connector/mechanical interface.
- Grounding and shielding strategy.

## 8. Version discipline

This is a separate microphone-system workstream. No microphone circuitry is authorized for the Twin/Bassman cabinet daughtercard or cabinet MAINBOARD. Changes to the cabinet system require explicit system-level review.
