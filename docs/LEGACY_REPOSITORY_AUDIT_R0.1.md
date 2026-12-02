# Legacy engineering-material audit — R0.1

**Date:** 2026-12-02  
**Legacy source:** `miloszcichecki/Fender-Twin-Reverb-simulator-`, branch `tube-head/ab763-reference-r0.6`, inspected head `a4431cdeb72df369ec558c940f7997016a0756d9`.  
**Purpose:** recover useful work without importing an unreviewed branch wholesale.

## Executive finding

The legacy branch contains substantial source analysis and staged tube-head SPICE work. It is not yet a complete, validated reference for the currently agreed scope. In particular, its R1.8I integrated deck includes reverb and optical-tremolo circuitry, while the agreed scope for this repository excludes the Normal audio channel, reverb module and optical tremolo/modulation.

The old files are evidence and engineering inputs—not a released schematic or a validated whole-amplifier model.

## Reusable source-derived information

- Fender factory C-FD Twin Reverb AB763 schematic and matching layout were identified and visually audited in the legacy documentation.
- Vibrato input and first stage, Twin-specific tone stack, Bright/Volume network, second stage, dry-node path, PI, output-stage and PSU source facts are documented in the legacy source-traceability and node-map files.
- The factory PI/output architecture is recorded as a 12AT7 long-tailed pair, four 6L6GC push-pull output tubes, fixed bias, 4-ohm speaker output and global NFB.
- The factory power supply is documented around a 340-0-340 VAC HT secondary, silicon rectifier strings, series reservoir capacitors, choke and downstream B/C/D filtering.
- Circuit Codex tube model files have a stated CC0 1.0 provenance and explicit limitations; their upstream source and model methodology are recorded in the legacy model README.

## Material that must not be copied as the new reference without correction

### R1.8I integrated deck

Legacy file: `hardware/tube_head/tests/AB763_VIBRATO_4X6L6_LIVE_PSU_OT_NFB_R1_8I.cir`.

It includes:
- reverb driver and reverb return/mix blocks;
- optical tremolo oscillator, NE-2 lamp and roach/LDR blocks;
- Vibrato intensity/optical PI interface;
- live Hammond 290FEX PSU and bias network;
- 12AT7 PI, four 6L6GC models, Hammond 1750W OT and 4-ohm load.

It is therefore not a scope-correct starting netlist for the new repository. It also labels itself an integration qualification rather than the final scope-clean reference. Reconstruct the agreed dry path deliberately rather than simply deleting include lines: the original factory circuit has shared cathode networks and frequency-dependent branch loading.

### R1.8K checkpoint and NFB

The latest legacy checkpoint reports:
- R1.8b PASS only for limited small-signal integration gates; load power about 0.512 mW.
- R1.8f open-loop NFB test FAIL at its first 10 Hz point (|T| = 0.183143, −14.744 dB, phase +143.041°).
- R1.8g speaker-load diagnostic found multiple −180° crossings and negative gain-margin candidates for both tested OT orientations.
- R1.8c Middlebrook return-ratio measurement remained OPEN; its known-gain fixture must be validated before trusting DUT margins.
- R1.8h live PSU run was not present in the inspected Actions history.

These are not to be silently relabelled PASS. Reconcile sign convention and complex loop response before changing OT polarity or accepting NFB.

### Models and replacement hardware

- Legacy 6L6GC Koren model: CC0 source attribution is recorded, but it is fitted to one RCA Class-A1 anchor and explicitly omits grid current and heater behaviour. High-drive operation near Twin plate/screen voltages is extrapolation.
- Legacy 12AX7/12AT7 models: CC0 anchor-point fits; retain provenance and limitations and validate against the actual Twin load lines.
- Hammond 1750W / Fender 125A29A replacement-equivalent OT: useful candidate, not an original Fender OT model. Existing model is linear and omits core nonlinearity/hysteresis and other parasitics.
- Hammond 290FEX: replacement power transformer model, not the factory TR1. Its bias tap and secondary characteristics differ from the original transformer assumptions and require complete-system evaluation.
- Do not copy the historical 6L6GC Immler/diyaudio model or the Cordell BC550C model into this public repository until redistribution rights are established.

## Critical source-topology issue to resolve

The factory Vibrato dry route is not electrically isolated from every excluded branch:

1. The Vibrato second-stage cathode node [A] is shared with the Normal-channel second stage.
2. The dry mix-driver cathode node [E] is shared with the reverb recovery triode.
3. The reverb-send branch loads the dry node.
4. The optical Intensity/LDR network loads the dry mix-driver output.

The product scope excludes the Normal signal path, reverb module and optical modulation. That does not justify ignoring their source-documented shared-node or loading consequences. Before the schematic is frozen, decide from the original topology and the agreed dry-only boundary how the retained tube stages are biased and loaded. Do not silently add a complete Normal signal path, a reverb module, a virtual LDR, or arbitrary dummy loads.

## Transfer policy

- Reconstruct from the factory C-FD schematic/layout and the '65 Twin manual.
- Use legacy documents as cross-checks and evidence; preserve their original status labels and limitations.
- Recreate netlists in this repository from audited source facts; do not wholesale copy the legacy branch.
- Do not import a model unless its license/provenance is clear and its pin order is verified.
- Do not claim a whole-amplifier SPICE PASS until the exact scope-correct complete deck has been run and its raw logs reviewed.
