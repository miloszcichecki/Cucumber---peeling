# Project brief

## Objective

Create a trustworthy SPICE reference reconstruction of the original Fender Twin Reverb AB763, then use that validated reference to guide a practical analog/solid-state implementation. The first deliverable is the original working tube amplifier model—not a preamp-only approximation.

## Included system

- Vibrato channel signal path, from the guitar input through the original tube stages
- Original power supply and relevant filtering/decoupling
- Original phase inverter
- Original push-pull output stage
- Output transformer and representative speaker/load network
- Global negative-feedback path and its interaction with the output stage

## Explicit exclusions

- Normal channel
- Reverb module
- Tremolo/optical modulation circuitry

The exclusions are deliberate scope decisions, not unfinished tasks.

## Required outputs

1. Source-backed schematic transcription and node/component map.
2. Complete connected SPICE netlist with documented model provenance.
3. Operating-point, AC, transient/nonlinear and stability results.
4. Tolerance, sensitivity and corner-case report.
5. Frozen reference checkpoint with reproducible test decks.
6. Subsequent one-block-at-a-time replacement studies, each compared against the reference.
7. Final implementation package: schematic, BOM, netlist/model bundle, PCB design data and validation report.

## Method

Work from the original circuit topology and source documentation. Preserve the actual loading and feedback between blocks. Separate circuit facts, model assumptions and measured/simulated observations. Resolve discrepancies before changing the design.

## Transformer policy

Evaluate candidate replacement transformers using their documented ratios, winding resistances, current ratings, insulation and practical supply/bias conditions. A simplified SPICE model may omit leakage, capacitance, core nonlinearity or saturation; state those omissions and do not treat them as proof of hardware incompatibility. Assess required voltage/bias adjustments at the complete-amplifier level.

## Tolerance philosophy

Represent vintage production spread with credible minimum/typical/maximum values and sensitivity analysis. Use manufacturer-specific models where they materially affect behaviour, especially for active devices; do not create false precision by requiring a unique SPICE model for every passive component.
