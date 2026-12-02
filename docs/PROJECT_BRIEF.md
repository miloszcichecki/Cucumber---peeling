# Project brief

## Objective

Create a trustworthy SPICE reconstruction of the **complete original Fender Twin Reverb AB763**, as if preparing a one-to-one engineering clone. Only after the complete reference has been transcribed, modelled and validated may blocks be removed or replaced for the later semiconductor design.

The factory reference and the eventual product are separate deliverables with separate scopes.

## Complete factory reference — included system

- Both Normal and Vibrato channels, including all input jacks, switching/normalled contacts, preamp stages, tone stacks, volume controls and inter-channel coupling/mixing
- Complete spring-reverb electrical system: send network, driver tube, reverb transformer, tank input/output interfaces, recovery stage, return/mix network and all associated loading
- Complete tremolo/“Vibrato” modulation system: oscillator, control network, opto/LDR element and its loading/modulation of the signal path
- All shared triodes, cathode networks, grid returns, plate loads, mixing nodes and other shared DC/AC paths
- Original power supply: mains transformer, rectification, reservoir/filter sections, B+ distribution, bias supply and heater supply
- Original phase inverter and complete four-6L6GC push-pull output stage, including grid/screen resistors, bias and parasitics where supported
- Output transformer with winding ratio, winding resistance, leakage/magnetizing behaviour and documented limitations
- Complete factory speaker system and cabinet load, represented by frequency-dependent loudspeaker impedance and an appropriate electro-mechanical model; a fixed nominal 4-ohm resistor is a diagnostic comparison only
- Global negative-feedback loop, output tap, polarity, compensation and interaction with the actual load
- Relevant wiring, grounding, control settings, switching states and external interfaces required to define a reproducible operating condition

## Reverb and speaker fidelity

The reference must include the actual spring tank as an electrical/mechanical subsystem to the fidelity supported by source data. If a detailed physical spring model is unavailable, preserve the measured/documented tank interface and use a clearly labelled behavioural or measured transfer-function model. Do not silently replace the tank with an arbitrary dummy load.

For the speaker system, establish the historically correct factory speaker configuration and candidate speaker type(s) from reliable sources. Model each driver and cabinet contribution as far as credible parameters allow. Record impedance versus frequency, resonance, voice-coil inductance and electromechanical parameters. Keep a 4-ohm resistor test as a separate baseline, not as the complete speaker model.

## Later semiconductor product

The eventual solid-state implementation may have a narrower scope, potentially retaining the Vibrato channel and a semiconductor tremolo equivalent while omitting the spring reverb and/or Normal channel. Those are future product decisions, not exclusions from the factory reference.

Before removing any factory block, quantify its DC and AC loading, effect on neighbouring operating points, source/load impedances, signal transfer, shared-node interactions and relevant dynamic behaviour. Replace each removed block with an explicit equivalent only where needed to preserve the desired reference behaviour. Validate one substitution at a time against the frozen complete reference.

## Required outputs

1. Source-backed complete schematic transcription, pin-to-pin net map and component register.
2. Complete connected SPICE netlist and model provenance.
3. Defined external interfaces and operating/control states.
4. DC operating-point, AC, transient/nonlinear, load-interaction and stability results.
5. Frequency-dependent output transformer and speaker-system models, with stated validity limits.
6. Reverb tank interface/transfer model with provenance and stated fidelity.
7. Vintage tolerance, sensitivity and corner-case report.
8. Frozen complete-reference checkpoint with reproducible test decks and raw logs.
9. Later one-block-at-a-time replacement studies against the complete reference.
10. Final implementation package: schematic, BOM, netlist/model bundle, PCB design data and validation report.

## Method

Work from the original factory schematic, layout, service documentation and verified component data. Transcribe the entire connected circuit before simplifying. Preserve original topology and nominal values. Separate source facts, inferred details, model assumptions, calculations and actual simulation observations. Resolve discrepancies and loading paths before changing the design.

## Transformer policy

Evaluate original transformer data and replacement candidates separately. Use documented turns ratios, winding resistances, current ratings, insulation and supply/bias conditions. A simplified SPICE model may omit leakage, capacitance, core nonlinearity or saturation; state those omissions and do not treat them as proof of hardware incompatibility. Assess any replacement in the complete amplifier and load context.

## Tolerance philosophy

Represent vintage production spread with credible minimum/typical/maximum values and sensitivity analysis. Use manufacturer-specific models where they materially affect behaviour, especially for active devices; do not create false precision by requiring a unique SPICE model for every passive component.

## Evidence and checkpoint discipline

Every result is labelled PASS, FAIL, BLOCKED or NOT RUN. Never report an unexecuted simulation as a pass. Preserve source revisions, raw logs, exact netlist revisions, test conditions and restore checkpoints.
