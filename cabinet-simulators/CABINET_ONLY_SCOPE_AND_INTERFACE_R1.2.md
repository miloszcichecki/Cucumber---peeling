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

## 3. Signal architecture

`Input → selected independent cabinet-simulator path → line-level cabinet output → separate common microphone-simulator module`

The Twin and Bassman cabinet signal paths must remain independent. They may share the central ±12 V / 0 V supply/backplane and ground, subject to measured supply-coupling and crosstalk validation. Sharing a supply does not permit signal-path summing or shared tone-shaping elements.

The cabinet output contract must define nominal level, maximum unclipped level, output impedance, load range and connector/pinout before final board release. Do not design the cabinet output around a microphone model.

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

- One shared central ±12 V / 0 V power/backplane is permitted.
- Preferred passive components are THT; SOIC op amps must be supplied on preassembled THT adapters.
- Current board envelope target: 60 × 90 mm, subject to thermal, routing and mechanical verification.
- CAB-F1 remains Jensen C12N 2×12.
- CAB-F2 remains Jensen P10R 4×10.
- No additional cabinet families are in scope.

## 6. Release gate

Neither cabinet channel is complete or fabrication-ready until its cabinet-only target, real-op-amp implementation, AC/transient/noise/tolerance behaviour, output contract, independent signal path, shared-rail crosstalk and PCB DRC are validated.

The separate microphone module is not a dependency for completing or validating either cabinet-only board. Its later interface must not force microphone modelling into these boards.
