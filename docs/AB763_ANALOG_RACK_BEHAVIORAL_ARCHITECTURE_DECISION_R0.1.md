# Fender Twin Reverb AB763 — analog rack behavioral-replica architecture R0.1

**Date:** 2026-12-03  
**Repository / branch:** `miloszcichecki/Cucumber---peeling` / `main`  
**Status:** USER-ACCEPTED PRODUCT DIRECTION; BLOCK ARCHITECTURE AND FEATURE IMPLEMENTATION STILL OPEN

## 1. Product objective

Build a practical, serviceable, tube-free **analog rack Fender Twin Reverb AB763 behavioral replica**. The target is the closest achievable reproduction of the modeled factory reference's guitar-input response, control interaction, gain structure, frequency response, dynamics, clipping/compression, recovery and output behaviour, with an **analog speaker/cabinet simulator** at the line output.

The objective is not mathematical identity under every imaginable condition. It is to match the frozen factory reference within a declared operating envelope and to preserve the controls and musical response that define the Twin Reverb.

## 2. Accepted design strategy: combine functional reconstruction and behavioral matching

Use a hybrid of the two approaches:

- **Functional/topological route (A):** preserve the original signal-path organization, control networks, loading relationships and stage interfaces wherever they materially determine the reference behaviour. Retain the original passive tone-stack topology and real Bass, Treble, Mid and Volume controls.
- **Whole-amplifier behavioral route (C):** use measured/simulated port behaviour and nonlinear/dynamic transfer targets from the complete factory reference to design each replacement block. Do not force a one-to-one transistor imitation of every tube function where another analog topology matches the reference more accurately or robustly.
- Combine them block by block. A stage may use discrete BJT/JFET/MOSFET devices, diodes, op-amps or a hybrid network, selected by measured performance, stability, serviceability and tolerance robustness—not by an ideological requirement that everything be discrete.

The complete factory SPICE reconstruction in this repository remains the comparison baseline. Preserve its canonical decks, models, measurements and logs. Existing calculations are reusable evidence, but a result is considered closed only when its exact validation gate and evidence are recorded as PASS.

## 3. Product-level requirements

- Rack-mounted analog hardware; no digital amp modelling in the signal path.
- Preserve the Fender Twin Reverb's functional identity and user controls. Do not silently remove channels, reverb, tremolo/vibrato or control interactions; any final product-scope reduction requires a separately documented decision.
- Preserve the original HIGH/LOW input behaviour and input loading.
- Preserve the passive tone-stack topology and real potentiometer interaction.
- Reproduce the complete relevant gain, loading, headroom, nonlinear, transient and recovery behaviour, not only a static frequency-response curve.
- Include an analog speaker/cabinet simulator. Its target must derive from the reference speaker/cabinet model and must account for relevant output-stage/load interaction; a generic post-EQ curve alone is not sufficient evidence of a faithful Twin output.
- Provide a line-level output suitable for recording/interface use. Any additional power-amplifier output is a separate scope item and must not be assumed.
- Use the common symmetric analog supply architecture already accepted in D-016. ±15 V is the existing baseline; the final rail value remains open pending connected validation.
- Prefer THT components for serviceability. ICs are allowed when they improve fidelity, stability or practicality; SMD-only ICs must be mounted on suitable THT adapters/modules.

## 4. Reference-model and replacement discipline

1. Do not restart completed reference calculations or overwrite accepted evidence.
2. First inventory the current complete-reference model, its validated blocks, open gates and known model limitations.
3. Resolve the outstanding reference-model validation blockers before treating the model as a frozen acceptance baseline. In particular, do not mark tube-model AC small-signal linearization PASS without its actual test evidence.
4. Create a product block map from the reference: inputs, preamp stages, tone stack, mixing, reverb/tremolo paths, phase-inverter/output-stage behaviour, output/load interaction and speaker/cabinet transfer.
5. For each product block, define its reference boundary, source/load impedance, DC operating point, loaded gain/phase, headroom, nonlinear transfer, transient/recovery behaviour and tolerance envelope.
6. Replace one functional block at a time while preserving the real neighbouring loading. Validate the connected path after every substitution.
7. Only promote a block after nominal, temperature, component-tolerance and device-spread checks meet its declared gates.
8. Keep failed topology experiments isolated and archived. Do not let a local bias/current-mirror research fixture dictate the whole product architecture.

## 5. Immediate change of direction

The recent C5 current-source/mirror experiments are a narrow auxiliary research thread, not the main route to the complete rack product. Candidate D failed independent ±1% mirror-set corners (1/12 passed). Candidate E Wilson sink failed its coarse and paired nominal gates; no E candidate is accepted. Preserve the scripts, decks and artifacts as negative evidence, but stop further resistor-only tuning of these candidates unless a new system-level requirement makes the subcircuit essential.

Resume product work from the complete AB763 reference and the already established functional block results. Prioritize a connected, audible signal path over further isolated bias-network optimization.

## 6. Non-goals and restrictions

- Do not require a physical Fender amplifier as a prerequisite; the repository's factory-reference model is the available engineering baseline.
- Do not claim universal zero difference from every real Twin Reverb. Real vintage amplifiers themselves vary.
- Do not freeze a production BOM or PCB from isolated fixture results.
- Do not use the factory high-voltage tube rails in the semiconductor product.
- Do not substitute a digital IR/convolution cab simulator for the requested analog cab simulator without explicit user approval.

## 7. Acceptance evidence

The final product must have reproducible evidence for:
- input impedance and HIGH/LOW input response;
- control law and tone-stack interaction across useful knob settings;
- loaded gain/frequency/phase response by block and full signal path;
- clipping onset, symmetry/asymmetry, harmonic spectrum, compression and recovery;
- transient response and supply interaction;
- output-stage and speaker/cabinet interaction;
- analog cab simulator response and output level/headroom;
- noise, hum susceptibility, stability and inter-block crosstalk;
- component tolerance, temperature, active-device spread and supply corners;
- a documented comparison against the frozen factory reference.

**Current status:** architecture direction accepted; implementation is not yet validated. No production BOM/PCB approval is implied.
