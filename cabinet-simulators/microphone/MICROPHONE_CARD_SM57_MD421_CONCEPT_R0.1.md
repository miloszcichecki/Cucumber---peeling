# MICROPHONE CARD — SM57 + MD 421 CONCEPT R0.1

Date: 2026-12-07
Status: preliminary architecture brief only; not a circuit, validated model, or PCB.

## User-approved starting scope

- First microphone daughtercard contains two microphone simulations:
  - Shure SM57
  - Sennheiser MD 421
- Both simulations share one PCB.
- Card outline must not exceed the cabinet-simulation daughtercard outline; target envelope is the same or smaller. The cabinet-card envelope itself remains provisional pending the 805 connector/mechanical stack-up.
- Common system supply: +12 V / PWR_0V / -12 V.
- A separate manipulator/control card is anticipated for virtual microphone position and microphone axis.
- Initial system can use one manipulator and one microphone card. Architecture should allow adding a second manipulator and second microphone card later, without redesigning the existing cabinet MAINBOARD.
- This workstream is independent of the current Twin/Bassman PCB pair. It must not interrupt, overwrite, or silently change the cabinet-card electrical design.
- PSU PCB remains out of scope.

## Signal-processing intent

The two microphone models are not to be reduced to static EQ curves alone. The target is a practical analog, low-latency approximation of:
1. the microphone's on-axis frequency response and broad tonal signature;
2. off-axis spectral change as the microphone axis is rotated relative to the source;
3. position-dependent tonal change as the virtual microphone moves across the speaker radiating surface;
4. where justified by the model, distance/proximity-dependent low-frequency behavior for directional dynamic microphones.

The position and axis controls should be defined as separate dimensions. Do not conflate radial position on the speaker with off-axis angle or microphone distance.

## Architecture candidates — not yet selected

- Two parallel signal paths, one SM57 and one MD 421, with a microphone selector at the output.
- One shared position/axis control bus applied to the selected microphone path.
- Optional second manipulator later for independent control or a second microphone card.
- A future multi-card implementation should reserve distinct control and audio routing interfaces rather than assuming that a single shared pot bus can drive every card indefinitely.

## Modeling and validation requirements

- Obtain trustworthy published frequency-response and polar/off-axis data for each microphone model.
- Digitize/approximate curves at a modest number of meaningful angles and positions; avoid false precision beyond the available published data.
- Fit analog filter stages and verify the resulting magnitude response with SPICE/AC sweeps.
- Check control law smoothness, endpoint behavior, level matching, headroom on ±12 V, noise, and interaction between position and axis.
- Preserve the cabinet simulator's output as the source feeding the microphone card; do not insert room, microphone preamp, or speaker-power-stage modeling unless separately approved.

## Open decisions

- Whether the two microphone paths are selected one-at-a-time or can be blended.
- Whether position is a continuous control, stepped selector, or coarse/fine combination.
- The intended position coordinate: center-to-edge radial travel, discrete cone zones, or another user-facing scale.
- Axis range and control law (e.g. on-axis through progressively off-axis).
- Whether distance/proximity is included in the first revision or deferred.
- Whether the first manipulator controls both microphone models in common, or whether each model gets independent settings.
- Exact connector and mechanical compatibility with the MAINBOARD card interface.

## Version discipline

This concept note is a separate workstream. No microphone circuitry is authorized for the Twin/Bassman daughtercard or cabinet MAINBOARD by implication. Any shared interface changes require an explicit system-level review.
