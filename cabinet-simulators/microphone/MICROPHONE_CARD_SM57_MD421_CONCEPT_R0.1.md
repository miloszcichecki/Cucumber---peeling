# MICROPHONE SIMULATOR SYSTEM — SM57 + MD 421 CONCEPT R0.5

Date: 2026-12-07
Status: staged operating plan confirmed by user; circuit design, signal levels, connectors and PCB layouts remain preliminary.

## 1. Overall system and staged build strategy

The microphone simulator is a modular system downstream of the Twin/Bassman cabinet simulator. Microphone modelling, position/axis processing and output blending/mastering are separate functional cards/modules.

The design must anticipate the complete future system, but the first build must be useful with only one active microphone channel and one set of controls. Do not populate or build the entire future system before the first working chain is validated.

### Stage 1 — first usable system

The user can select:
- one cabinet simulation: Fender Twin or Bassman (one at a time, via the cabinet selector);
- one microphone model: Shure SM57 or Sennheiser MD 421 (one at a time, via the microphone-model selector);
- one set of position/axis controls.

Only one microphone signal path is active and used initially. It is designated **MIC 1 OUT**. There is no MIC 2 output in the first usable configuration, and no blend/SUM function is required to start working.

The first system therefore provides a practical chain:
**one selected Fender cabinet → one selected microphone model → one position/axis setting → MIC 1 OUT**.

This is the immediate target for circuit design, SPICE validation and first hardware.

### Stage 2 — second independent microphone channel

The architecture and interfaces must already anticipate a second microphone channel:
- add/populate a second independent microphone signal path, MIC 2, **on the same microphone-simulation card as MIC 1** (not on a separate second microphone-simulation card);
- the one microphone-simulation card provides distinct MIC 1 and MIC 2 channel outputs;
- allow MIC 1 and MIC 2 to select SM57 or MD 421 independently;
- provide a second independent set of position/axis controls on the separate position/axis card system;
- feed the first manipulator from the MIC 1 output and the second manipulator from the MIC 2 output of that **same microphone-simulation card**. Each manipulator handles only its corresponding channel;
- support all pairings: SM57+SM57, SM57+MD421, MD421+SM57, MD421+MD421;
- distribute the selected cabinet signal to both paths through suitable high-impedance/buffered fan-out;
- provide separate MIC 1 OUT and MIC 2 OUT.

The second microphone path is an expansion/population of the same microphone-simulation card, not a second microphone-simulation card. The second manipulator is a separate control/processing path on the position/axis card system. The first-stage design must reserve the required channel, connector, power and control interfaces so this expansion does not require a complete redesign.

### Stage 3 — blend, master and monitor module

Add a separate downstream BLEND/MASTER/MONITOR module. This module is not required for the first usable single-microphone chain, but its future interface must be anticipated.

## 2. Microphone simulation card — immediate engineering target

- Develop and validate the analog simulation of SM57 and MD 421 first.
- Initially, one active signal path selects between SM57 and MD 421.
- The initial path has one output, MIC 1 OUT.
- Do not implement position, axis, blend, monitor or output master functions on this card; these belong to separate modules.
- Design the microphone-simulation PCB as a dual-channel-capable card: MIC 1 and MIC 2 are two independent paths on this same card. Stage 1 may populate/use MIC 1 only; Stage 2 populates/enables MIC 2 on the same card without changing MIC 1's response or loading.
- Reserve a clearly defined expansion/interface strategy for MIC 2, its independent model selector and its independent control connection. MIC 1 and MIC 2 must both originate from this one microphone-simulation card. Exact connector pinout and physical implementation remain to be designed.
- When Stage 2 is implemented, each channel must have its own model selection and signal path; no passive summing or shared level control.

## 3. Separate position and axis system

Position and axis/angle are distinct physical-model parameters.

- Position/axis processing and manipulators are separate card(s), not integrated into the microphone-model card.
- Stage 1 uses one set of position/axis controls for the single active MIC 1 path.
- Stage 2 adds a second independent manipulator/control path for MIC 2. Its signal input is the MIC 2 channel output from the same microphone-simulation card that provides MIC 1; it is not fed from a second microphone-simulation card. The system interface and control architecture must reserve this expansion now.
- Do not force the two future channels to share a single control bus in a way that prevents independent operation.
- Exact position scale, axis range/control law, continuous/stepped implementation, and distance/proximity inclusion remain open pending response modelling and source-data assessment.
- Distance/proximity, if modelled, is a third parameter and must not be conflated with speaker-surface position or off-axis angle.

## 4. Future BLEND / MASTER / MONITOR output module

When MIC 2 is added, a separate downstream module receives MIC 1 and MIC 2 and provides four independently level-controlled output branches:

- MIC 1 OUT: its own independent output-level control.
- MIC 2 OUT: its own independent output-level control.
- SUM OUT: blend/pan control sets the relative contribution of MIC 1 and MIC 2; SUM has its own independent output-level control.
- MONITOR OUT: carries the blended signal and has its own independent monitor-level control.

**Critical independence requirement:** changing the level of any one physical output must not change the signal level or blend ratio at any other output.

Examples:
- Turning down MIC 1 OUT must not change MIC 1's contribution to SUM or MONITOR.
- Turning down MIC 2 OUT must not change MIC 2's contribution to SUM or MONITOR.
- Turning down SUM OUT must not change MONITOR OUT.
- Turning down MONITOR OUT must not change SUM OUT or either individual mic output.

The output module must split/buffer signals into independent branches before the individual output attenuators. The blend network receives its own buffered feeds, not the already attenuated physical MIC output nodes. SUM and MONITOR each receive separate output buffers and independent level controls after the blend stage (or an electrically equivalent topology proven by simulation). No outputs may be passively tied together.

Required future workflows:
- Record MIC 1 and MIC 2 separately while monitoring the blended mix.
- Record SUM while monitoring the same blended mix.
- Record MIC 1, MIC 2 and SUM simultaneously where the recording interface has enough inputs, with MONITOR independently adjustable.

The blend law (constant-voltage or constant-power) and centre behaviour remain to be selected and validated.

## 5. Electrical and physical boundaries

- Microphone-model card, position/axis card(s), and BLEND/MASTER/MONITOR module are separate functional modules.
- Intended common supply: +12 V / PWR_0V / -12 V, subject to headroom, noise, grounding and stability validation.
- PSU PCB remains out of scope.
- Cabinet simulator card remains unchanged; its selected output feeds the microphone system.
- Card outline, connectors, signal reference/grounding, control voltage ranges and pinouts remain to be designed and verified. Do not invent fabrication-ready mechanical details.
- The first-stage design should reserve future channel/control interfaces without unnecessarily populating unused circuitry or increasing the first card's complexity.

## 6. Modelling and validation requirements

For SM57 and MD 421:
- Obtain trustworthy published frequency-response and polar/off-axis data.
- Digitize/approximate curves at a sensible number of meaningful angles; do not imply precision beyond source data.
- Develop practical analog filter stages and verify magnitude response with SPICE AC sweeps.
- Validate model switching, level matching, ±12 V headroom, noise, clipping margin and stability.
- Validate the position/axis system separately and then in combination with each microphone model.
- When Stage 2 is added, validate channel independence, matching, crosstalk, independent controls and loading.
- When the output module is added, validate output independence by changing each level control and confirming all other output signals remain unchanged within a defined tolerance under representative loads.
- Validate blend law, SUM/MONITOR matching and simultaneous recording/monitor loading.
- No microphone preamp, room simulation, power-amp modelling or speaker-power-stage modelling unless separately approved.

## 7. Open engineering decisions

- Exact position coordinate and range.
- Axis range and control law.
- Whether distance/proximity is included in the first position/axis implementation.
- Continuous versus stepped controls.
- Analog filter topology and selector implementation for SM57/MD421.
- Nominal and maximum signal levels, output impedance and permitted external load.
- Second-channel implementation: duplicate card or expansion section.
- Future control-interface connector and pinout.
- Blend law and centre behaviour.
- Inter-card grounding, shielding and mechanical interface.

## 8. Version discipline

This is a separate microphone-system workstream. No microphone circuitry is authorized for the Twin/Bassman cabinet daughtercard or cabinet MAINBOARD. Changes to the cabinet system require explicit system-level review.
