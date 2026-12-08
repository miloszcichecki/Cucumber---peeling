# CAB / MIC RACK 2U — CANONICAL SYSTEM DECISIONS R3.53

**Status:** binding architecture baseline for all subsequent schematic and PCB work  
**Branch:** `work/cab-mainboard1-inputs-panel-harness-r3.53`  
**Scope:** 2U analog Cab Sim / Mic Sim rack; this is NOT the separate Twin Reverb AB763 amplifier project.  
**Rule:** if an older note, sketch, README diagram or conversational summary conflicts with this document, this document and later explicitly approved revisions take precedence. Never silently revive a superseded topology.

## 1. Product and board architecture

- Rack enclosure: 2U, external depth target 260–270 mm.
- The system is modular and intended to support eight independent CAB simulations, selected by a front-panel mechanical 1-of-8 selector.
- CAB-FENDER first card carries two independent circuits: Twin Reverb 2×12 Jensen C12N and Tweed Bassman 5F6-A 4×10 Jensen P10R. The two filters remain electrically separate.
- CAB filtering models speaker + cabinet only. Microphone response, microphone choice, virtual position and on/off-axis response belong exclusively to the separate MIC/MANIP subsystem.
- CAB and MIC cards share only deliberately designed power/reference infrastructure; their audio/filter networks remain independent.
- Controls and selectors are panel-mounted, not mounted directly on signal PCBs. Panel controls connect through keyed, locking wire harnesses.
- Construction preference: THT components, DIP/socketed ICs or suitable THT adapters, single-sided home-etched PCB wherever practical. No requirement for the user to solder SMD parts.

## 2. Mainboard 1 input path — binding topology

There are TWO separate input-conditioning stages. They are both powered and may process signal simultaneously.

### LINE path
- Rear LINE connectors: separate balanced XLR and 6.3 mm jack accepting balanced TRS or unbalanced TS.
- A panel mechanical source selector chooses rear XLR or rear jack. Do not hard-parallel the two sources.
- A separate front-panel 6.3 mm LINE jack has priority and mechanically disconnects/overrides both rear LINE sources before the single LINE conditioning stage.
- One LINE input stage performs balanced reception/desymmetrization where needed, TS handling, impedance definition and level matching.

### INSTRUMENT path
- Rear 6.3 mm TS instrument jack.
- Front 6.3 mm TS instrument jack with mechanical priority; inserting the front plug disconnects the rear source before the one INSTRUMENT input stage.
- One high-impedance INSTRUMENT input stage performs impedance definition and level matching.

### Selection and distribution
- LINE and INSTRUMENT stages each produce their own prepared, level-matched output: `LINE_PREP` and `INST_PREP`.
- A front-panel mechanical LINE/INSTRUMENT selector is placed AFTER both conditioning/level-matching stages.
- The selector chooses one prepared signal and feeds the common Mainboard 1 buffer/distribution driver.
- The common driver fans the selected signal out to all eight CAB modules simultaneously. All eight modules may remain powered and process signal, even though only one CAB output is listened to.
- Do NOT move the LINE/INSTRUMENT selector ahead of the input stages. Do NOT replace the two input stages with one universal raw-input stage.
- The input stages must be normalized for suitable common output level and impedance. Exact gains and component values remain open until nominal/maximum source levels and clipping margin are specified.

## 3. CAB output selection — one-way path to Mainboard 2

- Each of the eight CAB modules supplies one independent output hot conductor to Mainboard 1.
- Mainboard 1 has an 8-way keyed/locking harness connector, `J-CABSEL`, carrying exactly the eight CAB output hot conductors to the eight throws of the front-panel mechanical 1-of-8 CAB selector.
- The selector's common contact sends the selected CAB hot signal on a separate shielded lead directly to a dedicated input connector on Mainboard 2, `J-CAB-IN`.
- The selected signal NEVER returns to Mainboard 1. It is not routed through a Mainboard 1 connector, pad, trace or second-stage selector.
- The selector common output is NOT one of the eight J-CABSEL conductors. J-CABSEL is eight signals only.
- Signal reference is provided by the designated audio-ground conductor in the Mainboard 1 ↔ Mainboard 2 harness. Shield termination and the single system audio-ground/chassis bond must be explicitly engineered; do not casually bond signal ground, power 0 V and chassis together.

## 4. Mainboard 1 ↔ Mainboard 2 interconnect

The default board-to-board harness has four conductors:
1. +12 V
2. 0 V power return
3. −12 V
4. audio ground / signal reference

The selected CAB hot is a separate shielded lead from the selector common directly to Mainboard 2. A five-way combined connector is optional only if it is mechanically useful; it does not change the separate one-way selected-audio route.

## 5. Power and grounding

- Current rack-card rail target: +12 V / 0 V / −12 V shared across cards.
- No separate PSU per signal card.
- Power distribution and audio reference are separate design functions. Do not use the power 0 V conductor as an automatic substitute for the audio-ground routing.
- The precise AGND/PWR_0V bond point, shield terminations, chassis/PE bonds and return-current paths must be drawn as a system grounding plan before PCB release.
- Keep low-level input wiring and audio reference paths away from transformer primary wiring, rectifier charging loops and high-current returns.
- Do not change the agreed rail architecture or filter reference levels without explicit approval.

## 6. MIC / MANIP subsystem boundary

- MIC response networks are on separate MIC cards and may be selected independently of the CAB profile.
- Two independent manipulator paths are required; each has its own microphone selection, continuous centre-to-edge position control and on-axis/off-axis selection.
- The same microphone voicing may be selected by both paths simultaneously.
- No microphone, position or axis shaping is to be inserted into a CAB filter module.

## 7. Physical and connector rules

- All front-panel switches, rotary selectors, potentiometers and jack priority contacts are off-PCB panel components connected by keyed/locking harnesses.
- Every harness connector requires a documented pin-1 orientation and pin/function schedule, with strain relief.
- The 805-series 16P 2×8, 3.96 mm-pitch edge connector is an accepted mechanical candidate from the user's procurement decision; do not assume its detailed contact numbering, pad geometry, PCB thickness tolerance or edge-finger finish until the exact purchased part is measured or a reliable drawing is obtained.
- Tinned DIY edge contacts are an accepted fabrication direction, but must be checked with a physical coupon for fit, contact pressure, insertion wear and resistance before the production card artwork is frozen.
- Do not release board outline or edge fingers from seller dimensions alone.
- Preserve the 2U card clearance and the top-retention requirement: at least 5 mm free clearance above the complete installed retention-bar/fastener envelope. The retention contact land must be copper/component-free and must not be used to force a misaligned card into its connector.

## 8. Superseded statements — do not reuse

The following earlier architecture statements are superseded:
- “Input connectors → one input buffer → one selected CAB profile” as the complete rack routing. The current system has separate LINE and INSTRUMENT conditioning paths, then a selector, then a common driver feeding all eight CAB modules simultaneously.
- Any topology that returns the selected CAB signal from the front-panel CAB selector to Mainboard 1. The selected signal goes directly from selector common to Mainboard 2.
- Any suggestion that LINE/INSTRUMENT selection happens before their respective input-conditioning stages.
- Any suggestion that the CAB and MIC functions share filter networks or that microphone/axis processing is part of a CAB module.
- Any use of the separate Twin AB763 amplifier project's schematics, rail assumptions or PCB as if it were this Cab/Mic rack.

Older notes may still contain useful historical research, but they are not permission to restore a superseded signal path.

## 9. Engineering values deliberately NOT invented

The following must be established from the actual use case and circuit calculations before component values are frozen:
- LINE nominal and maximum level for XLR, balanced TRS and unbalanced TS.
- INSTRUMENT nominal and maximum peak level and required input impedance.
- Target common `LINE_PREP` / `INST_PREP` level, downstream headroom and allowed loudness mismatch.
- Exact input-device selection, gains, attenuation, RF protection and coupling/bias components.
- Exact jack/switch part numbers and their real contact-state tables.
- Connector pin numbering, cable/shield termination and system ground-bond location.

Do not silently substitute consumer/pro-audio conventions for user-approved signal limits. If no limits are available, mark them OPEN and request them.

## 10. Current implementation/release status

This document freezes the system architecture only. It is NOT a fabrication release.

- Mainboard 1 input-stage schematic: NOT YET CAPTURED.
- Mainboard 1 PCB: NOT YET RELEASED.
- CAB-FENDER rack-card KiCad schematic/PCB: NOT VERIFIED IN THIS branch baseline; do not claim routing/DRC completion without native files and reports.
- Exact input levels and gain budget: OPEN.
- Exact connector and switch part numbers: OPEN.
- Mainboard 2 selected-CAB input and MIC/MANIP circuit integration: OPEN.
- Electrical validation, ERC/DRC and prototype measurements: required before fabrication release.

**Change control:** every approved architecture change must update this canonical file and the affected schematic/netlist/PCB in the same revision. Keep a dated checkpoint before any change that affects routing, pinout, grounding, filter values or board geometry.
