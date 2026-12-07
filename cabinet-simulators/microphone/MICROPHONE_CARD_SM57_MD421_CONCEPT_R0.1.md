# MICROPHONE CARD — SM57 + MD 421 CONCEPT R0.3

Date: 2026-12-07
Status: user-confirmed dual-mic operating and output plan; circuit topology and PCB still preliminary.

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

## Updated two-microphone and output architecture — user-confirmed 2026-12-07

The user's latest decision supersedes the earlier assumption that Stage 1 operates only one microphone channel at a time.

### Initial microphone card (first build)

- Implement **two simultaneous, independent microphone signal paths**, designated MIC 1 and MIC 2.
- Both paths receive the selected cabinet-simulator signal. The fan-out must be buffered/high-impedance so that neither path changes the cabinet simulator's intended response or loads the other path.
- Each path must support the SM57 and MD 421 model choices. The two paths are independent audio channels; do not collapse them into one mono signal on the microphone card.
- Initially use **one shared set of position/axis manipulators** for both channels. The same position and axis settings therefore apply to MIC 1 and MIC 2 in this first implementation. Keep the control interface modular so independent controls can be added later without redesigning the audio paths.
- Do not implement the blend/pan control on the microphone card. Keep its two outputs separate and available as MIC 1 and MIC 2.

### Separate downstream blend/master/monitor module

A distinct output module is planned after the microphone card. It receives MIC 1 and MIC 2 and provides:

1. Independent level control for MIC 1 output.
2. Independent level control for MIC 2 output.
3. A blend/panorama control setting the relative contribution of MIC 1 and MIC 2.
4. A dedicated SUM output carrying the blended signal.
5. A dedicated MONITOR output carrying the blended signal for listening.
6. Independent output-level controls for SUM and MONITOR.

The output routing must support both recording workflows without changing the monitoring path:

- **Separate recording:** record MIC 1 and MIC 2 on two inputs while MONITOR continuously carries the blended signal.
- **Blended recording:** record the SUM output while MONITOR carries the same blended mix.
- The user may also record separate microphones and SUM simultaneously if the external recorder/interface has enough inputs.

MIC 1, MIC 2, SUM and MONITOR must be electrically isolated/buffered as appropriate. Level controls and output loads must not cause cross-loading, alter the blend ratio unexpectedly, or make the monitor signal dependent on whether MIC 1/MIC 2/SUM are connected to a recorder. The blend stage should use a proper active summing/buffer topology rather than passively tying outputs together.

### Power and module boundaries

- Microphone card and blend/master/monitor module are separate functional PCBs/modules.
- Both are intended to use the system's +12 V / PWR_0V / -12 V rails, subject to headroom and noise validation.
- No power-supply PCB is included.
- The first build is **two mic paths + one shared position/axis control set**. A later revision may add independent manipulators per microphone; reserve a clean control/interface boundary but do not populate a second control set now.
- The cabinet card remains unchanged. Its selected output feeds the microphone-card input/fan-out only.

## Version discipline

This is a separate microphone workstream. No microphone circuitry is authorized for the Twin/Bassman daughtercard or cabinet MAINBOARD by implication. Shared interface changes require explicit system-level review.
