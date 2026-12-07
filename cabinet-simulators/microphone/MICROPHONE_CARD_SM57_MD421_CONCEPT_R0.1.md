# MICROPHONE CARD — SM57 + MD 421 CONCEPT R0.2

Date: 2026-12-07
Status: user-confirmed system operating plan; circuit topology and PCB still preliminary.

## User-confirmed staged operating plan

### Stage 1 — initial system

- Two Fender cabinet simulations are available on the cabinet card: Twin and Bassman.
- The cabinet selector chooses **one cabinet simulation at a time**.
- The first microphone card contains two selectable microphone models: Shure SM57 and Sennheiser MD 421.
- The microphone-model selector chooses **one microphone at a time**.
- One manipulator controls the active microphone simulation's virtual position and axis.
- Therefore, at this stage, only one complete chain is active: **one selected cabinet + one selected microphone + one manipulator**.
- No simultaneous two-microphone operation is required in Stage 1.

### Stage 2 — add a second microphone channel

- Add a second microphone card/processing instance and a second independent manipulator.
- Feed the selected cabinet signal to both microphone channels in parallel (fan-out/buffer as required; do not passively load the cabinet output).
- Each microphone channel independently selects either SM57 or MD 421.
- Each channel has its own position and axis controls.
- This must permit all four combinations:
  - SM57 + SM57
  - MD 421 + MD 421
  - SM57 + MD 421
  - MD 421 + SM57
- The two channels should be independently adjustable. Whether their outputs are summed, kept separate, or routed to a later mixer remains an explicit system-level decision.

### Stage 3 — further expansion

- Add further cabinet and microphone cards in later stages.
- Do not require redesign of the initial cabinet card or first microphone card to expand the system.
- Reserve a scalable signal/control interface and slot/routing strategy, but do not overbuild or populate unused channels now.

## Physical and electrical constraints

- First microphone card contains both microphone models on one PCB.
- Card outline must not exceed the cabinet-simulation daughtercard; target same or smaller. Cabinet-card outline itself is still provisional pending connector/mechanical stack-up.
- Common system supply: +12 V / PWR_0V / -12 V.
- A separate manipulator/control card is anticipated for position and axis.
- The microphone workstream is independent of the Twin/Bassman PCB pair. It must not interrupt, overwrite, or silently change cabinet-card electrical design.
- PSU PCB remains out of scope.

## Signal-processing intent

The two microphone models are not to be reduced to static EQ curves alone. Target a practical analog, low-latency approximation of:
1. each microphone's on-axis frequency response and broad tonal signature;
2. off-axis spectral change as the microphone axis rotates relative to the source;
3. position-dependent tonal change as the virtual microphone moves across the speaker radiating surface;
4. where justified by the model and available data, distance/proximity-dependent low-frequency behavior for directional dynamic microphones.

Position and axis are separate dimensions. Do not conflate radial position on the speaker with off-axis angle or microphone distance.

## Architecture implications

- Stage 1 needs a single active microphone signal chain, model selection (SM57/MD 421), and one manipulator's control signals.
- Stage 2 requires two independent microphone processing channels, each with its own model selection and position/axis controls.
- The selected cabinet output must be distributed to both channels without changing its intended load or response. Assess an active high-impedance fan-out/buffer when the second channel is introduced.
- Keep the first card's interface compatible with later duplication. Prefer clearly separated audio input, audio output, supply, and control connections; avoid a single shared pot bus that prevents independent operation.
- Do not assume the two mic outputs are summed on the microphone card. Preserve the option for separate outputs or downstream summing.
- No second manipulator is required or populated in Stage 1; only expansion provisions should be considered.

## Modeling and validation requirements

- Obtain trustworthy published frequency-response and polar/off-axis data for each microphone model.
- Digitize/approximate curves at a modest number of meaningful angles and positions; avoid false precision beyond published data.
- Fit analog filter stages and verify magnitude response with SPICE/AC sweeps.
- Check control-law smoothness, endpoint behavior, level matching, ±12 V headroom, noise, and interaction between position and axis.
- Preserve the cabinet simulator output as the source feeding the microphone card. Do not insert room, microphone preamp, or speaker-power-stage modeling unless separately approved.

## Remaining open decisions

- Exact user-facing position coordinate: center-to-edge radial travel, discrete cone zones, or another scale.
- Axis range and control law (on-axis through progressively off-axis).
- Whether distance/proximity belongs in Stage 1 or is deferred.
- Whether position is continuous, stepped, or coarse/fine.
- Exact connector and mechanical compatibility with the MAINBOARD card interface.
- Stage 2 output arrangement: two separate outputs, onboard blend, or downstream mixer.
- Whether stage 2 needs one physical second card or a duplicated instance using a revised multi-channel board. The operating requirement is two independent microphone channels; the physical implementation can be optimized later.

## Version discipline

This is a separate microphone workstream. No microphone circuitry is authorized for the Twin/Bassman daughtercard or cabinet MAINBOARD by implication. Shared interface changes require explicit system-level review.
