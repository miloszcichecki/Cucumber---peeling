# MICROPHONE SIMULATOR SYSTEM — SM57 + MD 421 CONCEPT R0.4

Date: 2026-12-07
Status: user-confirmed system architecture; circuit design, signal levels, connectors and PCB layouts remain to be developed and validated.

## 1. System architecture and build order

The microphone simulator is a separate modular system downstream of the Twin/Bassman cabinet simulator. Microphone modelling, position/axis processing and output blending/mastering are separate functional modules/cards.

The agreed build order is:
1. Design and validate the microphone simulation itself: two simultaneous, independent audio channels, MIC 1 and MIC 2.
2. Design the position/axis control and processing as separate card(s). Do not silently integrate these functions into the microphone-model card.
3. Design a separate BLEND/MASTER/MONITOR output module.
4. Integrate and validate the complete chain.

The microphone-model card must be designed with interfaces that permit the separate position/axis module(s) and output module to be connected without redesigning the microphone audio paths.

## 2. Microphone simulation card — first design target

- Two simultaneous, independent audio paths: MIC 1 and MIC 2.
- Each path can select either Shure SM57 or Sennheiser MD 421 independently.
- All four pairings must be possible: SM57+SM57, SM57+MD421, MD421+SM57, MD421+MD421.
- The selected cabinet-simulator output is distributed to both paths using a suitable high-impedance/buffered fan-out. Neither path may load or alter the cabinet simulator or the other path.
- The card provides two separate outputs, MIC 1 OUT and MIC 2 OUT. No passive summing or shared output-level control.
- Initially, both microphone channels may receive the same position/axis control values from the separate position/axis system, but the audio paths and model selection remain independent.
- Do not add blend/pan, monitor, or output master controls to this card.

## 3. Separate position and axis system

Position and axis/angle are distinct physical-model parameters, not interchangeable controls.

- Position/axis processing and its manipulators are to be implemented on separate card(s), not assumed to be part of the microphone simulation card.
- For the initial build, one set of position/axis controls may drive both microphone channels with common settings.
- Preserve a modular control interface so later independent position/axis control per microphone can be added.
- Do not decide the exact position scale, axis range/control law, continuous/stepped implementation, or whether distance/proximity is included until the microphone response model and source data have been assessed.
- Distance/proximity, if modelled, is a third parameter and must not be conflated with speaker-surface position or off-axis angle.

## 4. Separate BLEND / MASTER / MONITOR output module

This is a distinct downstream module receiving MIC 1 OUT and MIC 2 OUT. It must provide four independently level-controlled output branches:

- MIC 1 OUT: its own level control.
- MIC 2 OUT: its own level control.
- SUM OUT: blend/pan control sets the relative contribution of MIC 1 and MIC 2; SUM has its own independent output-level control.
- MONITOR OUT: carries the blended signal and has its own independent monitor-level control.

**Critical independence requirement:** changing the level of any one physical output must not change the signal level or blend ratio at any other output.

Examples:
- Turning down MIC 1 OUT must not change MIC 1's contribution to SUM or MONITOR.
- Turning down MIC 2 OUT must not change MIC 2's contribution to SUM or MONITOR.
- Turning down SUM OUT must not change MONITOR OUT.
- Turning down MONITOR OUT must not change SUM OUT or either individual mic output.

Therefore, the MIC 1 and MIC 2 signals must be split/buffered into independent branches before their respective output attenuators. The blend network must receive its own buffered feeds, not the already attenuated physical MIC output nodes. SUM and MONITOR must each have separate output buffers and separate level controls after the common blend signal (or equivalent topology proven to provide the same independence). No outputs may be passively tied together.

Required workflows:
- Record MIC 1 and MIC 2 separately while monitoring the blended mix.
- Record SUM while monitoring the same blended mix.
- Where the recording interface has enough inputs, record MIC 1, MIC 2 and SUM simultaneously while MONITOR remains independently adjustable.

The blend control is a relative balance/pan control between the two microphone signals. Its exact law (constant-voltage or constant-power) and centre attenuation must be selected and validated during circuit design.

## 5. Electrical and physical boundaries

- Microphone simulation card, position/axis card(s), and BLEND/MASTER/MONITOR module are separate functional modules.
- Common intended supply is +12 V / PWR_0V / -12 V, subject to headroom, noise, grounding and stability validation.
- PSU PCB is out of scope.
- Cabinet simulator card remains unchanged; its selected output feeds the microphone system.
- Card outline, connectors, signal reference/grounding, control voltage ranges and pinouts remain to be designed and verified. Do not invent fabrication-ready mechanical details.

## 6. Modelling and validation requirements

For SM57 and MD 421:
- Obtain trustworthy published frequency-response and polar/off-axis data.
- Digitize/approximate curves at a sensible number of meaningful angles; do not imply precision beyond the source data.
- Develop practical analog filter/control stages and validate frequency response with SPICE AC sweeps.
- Validate independent model selection in both channels, channel matching, level/headroom on ±12 V, noise, control interaction and stability.
- Validate the position/axis system separately and then in combination with each microphone model.
- Validate output independence by changing each output level control and confirming all other output signals remain unchanged within a defined tolerance, under representative output loads.
- Validate blend law, SUM and MONITOR matching, clipping margin and simultaneous loading/recording cases.
- No microphone preamp, room simulation, power-amp modelling or speaker-power-stage modelling unless separately approved.

## 7. Open engineering decisions

- Exact position coordinate and range.
- Axis range and control law.
- Whether distance/proximity is included in the first position/axis implementation.
- Continuous versus stepped controls.
- Exact analog implementation and selector topology for independent SM57/MD421 selection per channel.
- Signal nominal level, maximum level, output impedance and permitted external load.
- Blend law and centre behaviour.
- Connector/mechanical interface between the separate cards.
- Grounding and shielding strategy across the modules.

## 8. Version discipline

This is a separate microphone-system workstream. No microphone circuitry is authorized for the Twin/Bassman cabinet daughtercard or cabinet MAINBOARD. Changes to the cabinet system require explicit system-level review.
