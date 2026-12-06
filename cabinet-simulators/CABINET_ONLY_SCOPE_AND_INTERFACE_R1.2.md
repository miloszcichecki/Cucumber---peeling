# CAB FENDER — cabinet-only interface and scope contract R1.2

**Date:** 2026-12-06  
**Branch:** `cab-fender-twin-bassman`  
**Applies to:** CAB-F1 Twin 2×12 and CAB-F2 Bassman 4×10  
**Status:** BINDING ARCHITECTURE DECISION

## 1. Scope boundary

This project builds exactly two independent analogue **loudspeaker-cabinet simulators**:

- CAB-F1: Fender Twin Reverb 2×12, two Jensen C12N drivers, open/semi-open cabinet.
- CAB-F2: Tweed Bassman 5F6-A 4×10, four Jensen P10R drivers, cabinet/enclosure response.

These boards reproduce the tonal transfer attributable to the loudspeaker drivers and their cabinet/enclosure only.

## 2. Explicit exclusions from both cabinet boards

The following are not to be modelled, synthesized, fitted, or silently embedded in cabinet EQ:

- microphone frequency response or microphone type;
- microphone polar pattern or directionality;
- microphone distance, angle, axis, placement or off-axis response;
- room response, reflections, reverberation or ambience;
- microphone proximity effect;
- microphone-specific presence or high-frequency coloration.

No microphone-related control, switch, potentiometer, filter, connector setting or calibration belongs to either cabinet-simulator channel.

A microphone simulator is a separate future module/board. The same microphone-simulator set and the same control scheme must be usable with either cabinet simulator. Do not duplicate microphone models or microphone controls on the Twin/Bassman boards.

## 3. System architecture — central input selector, modular dual-simulator cards

The intended system is expandable to multiple cabinet cards. The first card contains Twin and Bassman; future cards may each contain two additional independent cabinet-simulator modules. The design must not hard-wire the system around a selector that only chooses Twin versus Bassman on the first card.

**Signal flow:**

`Guitar/line INPUT → common input protection/buffer → CENTRAL CABINET SELECTOR → selected cabinet module on selected card → common line output → separate common microphone-simulator module`

- The central selector is upstream of the cabinet modules and routes the input signal to exactly one selected module, wherever that module is physically located.
- Initial selector positions: Twin Reverb 2×12 and Bassman 4×10.
- The system architecture must allow further positions for two modules on each future card. With four dual-module cards, provision the architecture for up to eight cabinet choices; do not assume all eight are populated in the first build.
- The common input buffer, if used, must be wideband, low-noise, high-impedance and have adequate headroom. It must not perform cabinet-specific tone shaping.
- Each card has one shared power connector/backplane interface and two completely independent cabinet filter modules. All filters, gain/feedback networks, compensation and calibration elements remain dedicated to their own module.
- Each selected cabinet module feeds the common output bus. The selector must connect only the chosen module's input path; inactive modules must not receive signal through unintended paths or load the selected path.
- If the selector implementation requires separate input and output switching poles, implement them as a coordinated break-before-make selection so that only one cabinet module is connected at a time. Avoid switching transients and pops.
- The common microphone simulator remains on a physically separate downstream board. No microphone modelling or controls are placed on cabinet cards.

**Preferred implementation: one mechanically ganged, two-pole, eight-position rotary selector (2P8T), break-before-make.** Both poles share one shaft and detent position:
- Pole 1 routes the common buffered input to the input of the selected cabinet module.
- Pole 2 routes the output of that same selected cabinet module to the common line output feeding the separate microphone-simulator board.

Position mapping is identical for both poles: position 1 = card 1/module A, position 2 = card 1/module B, position 3 = card 2/module A, continuing through position 8 = card 4/module B. This ensures that input and output always select the same module. Only one module is connected at a time; unselected module inputs and outputs remain isolated from the selected signal path.

The preferred switch is a conventional passive mechanical rotary switch, not an electronic switching matrix. Confirm that a real 2P8T break-before-make part is available with suitable audio-contact quality, insulation, contact resistance, mechanical life and wiring arrangement. Check that the selected module input does not load the source excessively and that output contact resistance is negligible relative to the output/load impedance. Assess switching pops/clicks and provide sensible mute/discharge provisions only if measurements show they are needed. Do not add relays or analogue switch ICs unless a demonstrated electrical or practical requirement makes the mechanical solution unsuitable.

If the final selector is mounted on the front panel rather than the PCB, provide a simple two-pole/eight-position wiring harness or connector interface. Keep the two pole wiring physically paired and clearly labelled.

## 3.1 Shared infrastructure versus dedicated signal paths

Shared system-level elements may include the input connector, input protection, common unity-gain buffer, selector control, power supply/backplane, ground reference and final output connector. Each shared element must be verified for noise, headroom and crosstalk.

Within every dual-module card, the two cabinet paths remain fully independent. Sharing power or the input buffer does not permit shared tone-shaping, feedback or compensation components.

Each cabinet module must be validated independently and then revalidated in the complete multi-card system, including selector isolation and supply-mediated crosstalk.
## 4. What is intrinsic to the cabinet model

Permitted:
- individual driver response;
- cabinet/enclosure low-frequency loading and open-back/closed/ported behaviour;
- cabinet/baffle tonal effects that can be represented as a fixed, documented mono transfer function;
- multi-driver electrical wiring and its effect on the driver/enclosure model where justified by the equivalent circuit.

Not permitted:
- variable listener or microphone position;
- angle-dependent or axis-dependent transfer functions;
- spatial comb filtering dependent on microphone/listener coordinates;
- room/cabinet interaction or any microphone-specific response.

Where manufacturer charts are IEC-baffle driver curves rather than measured cabinet curves, label the distinction and uncertainty. Do not claim that a single mono analogue filter reproduces all spatial positions of a multi-driver cabinet. Choose and document one fixed cabinet-only reference target.

## 5. Existing project choices retained

- Each cabinet card contains two independent cabinet modules; the system uses a central input selector to select among modules across multiple cards. Each card shares the system ±12 V / 0 V supply/backplane.
- Preferred passive components are THT; SOIC op amps must be supplied on preassembled THT adapters.
- Current board envelope target: 60 × 90 mm, subject to thermal, routing and mechanical verification.
- CAB-F1 remains Jensen C12N 2×12.
- CAB-F2 remains Jensen P10R 4×10.
- No additional cabinet families are in scope.

## 6. Release gate

Neither cabinet channel is complete or fabrication-ready until its cabinet-only target, real-op-amp implementation, AC/transient/noise/tolerance behaviour, output contract, independent paths, central selector isolation, shared-rail crosstalk and PCB DRC are validated.

The separate microphone module is not a dependency for completing or validating either cabinet-only board. Its later interface must not force microphone modelling into these boards.
