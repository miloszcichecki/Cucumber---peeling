# Fender Twin Reverb AB763 — reference reconstruction

This repository is the working record for a staged reconstruction of the **original Fender Twin Reverb AB763** before any solid-state substitutions.

## Scope

- Reconstruct the original **Vibrato channel** and its complete original tube signal path.
- Include the original power supply, phase inverter, push-pull power stage, output transformer, speaker load and negative-feedback loop.
- Exclude the Normal channel, reverb module and tremolo/optical modulation.
- Do not begin block-by-block semiconductor replacement until the complete tube reference has been simulated, measured and documented.

## Workflow

1. Establish source schematic and component provenance.
2. Build the complete, connected tube reference circuit.
3. Validate operating points, AC response, transient/nonlinear behaviour, output stage/load interaction, NFB and stability.
4. Run realistic tolerance and sensitivity/corner analyses.
5. Freeze a validated reference checkpoint.
6. Only then replace one block at a time and revalidate the complete loaded system.

## Engineering rules

- Do not alter topology or component values merely to force a desired simulation result.
- First investigate reconstruction errors, model limitations, pinouts, winding polarity, supply boundaries and simulation setup.
- A practical replacement transformer (including a Hammond candidate) must be assessed in the complete amplifier context. A simplified transformer model failing to represent every physical effect is not, by itself, proof that the real replacement is unsuitable.
- Use realistic vintage-production min/typ/max ranges. Passive parts do not each need a manufacturer-specific SPICE model; active-device models must be credible and documented.
- Label every result as **PASS**, **FAIL**, **BLOCKED** or **NOT RUN**. Never report an unexecuted simulation as a pass.

## Repository map

- `docs/PROJECT_BRIEF.md` — scope and objectives
- `docs/DECISIONS.md` — binding design decisions
- `docs/VALIDATION_PROTOCOL.md` — required verification sequence
- `docs/STATUS.md` — current verified status and blockers
- `circuits/`, `models/`, `tests/`, `reports/`, `sources/` — implementation and evidence areas

## Reconstruction records

- [Factory-source register](sources/AB763_CFD_SOURCE_REGISTER.md)
- [First-pass Vibrato dry-path reconstruction map](circuits/reference/AB763_VIBRATO_DRY_RECONSTRUCTION_MAP_R0.1.md)
- [Component transcription register (CSV)](circuits/reference/AB763_COMPONENT_TRANSCRIPTION_REGISTER_R0.1.csv)
- [Legacy engineering-material audit](docs/LEGACY_REPOSITORY_AUDIT_R0.1.md)

## Status

The factory-source audit and first-pass reconstruction map are in progress. No complete, scope-correct AB763 netlist has yet been assembled or validated in this repository. See [docs/STATUS.md](docs/STATUS.md).

## Safety

This is an engineering simulation project, not a build or repair instruction. Tube amplifiers contain lethal voltages, including after power is removed. Physical work requires qualified personnel and appropriate discharge and measurement procedures.
