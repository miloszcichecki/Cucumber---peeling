# Fender Twin Reverb AB763 — complete factory reference reconstruction

This repository is the working record for reconstructing the **complete original Fender Twin Reverb AB763** as a one-to-one reference before any semiconductor substitutions.

## Scope

The factory reference includes both Normal and Vibrato channels, complete spring reverb and tank interface, complete tremolo/optical modulation, original power supply, all shared tube stages and loading paths, phase inverter, four 6L6GC output tubes, output transformer, global negative feedback, and the factory speaker/cabinet load.

A fixed 4-ohm resistor is a diagnostic load only; speaker-fidelity claims require a documented frequency-dependent loudspeaker model. The eventual semiconductor product is a separate, later scope and may omit or replace selected blocks only after the complete reference has been validated.

## Workflow

1. Establish factory schematic, layout, service-manual and component provenance.
2. Transcribe the complete connected circuit pin-to-pin, including controls, switching, grounding and external interfaces.
3. Build and validate the complete tube reference: operating points, AC, transient/nonlinear behaviour, reverb/tremolo interactions, output stage, OT, speaker load and NFB stability.
4. Run realistic vintage tolerance, sensitivity and corner analyses.
5. Freeze the complete factory reference with reproducible decks and raw logs.
6. Only then remove or replace one block at a time, quantifying loading changes and comparing each variant with the frozen reference.

## Engineering rules

- Do not simplify the canonical reference to force a desired simulation result.
- Do not silently replace the reverb tank or speaker system with arbitrary dummy loads.
- Keep diagnostic fixtures and reduced variants separate from the complete reference.
- Distinguish source facts, assumptions, calculations and actual simulation results.
- Label results PASS, FAIL, BLOCKED or NOT RUN. Never report an unexecuted simulation as a pass.
- Use realistic vintage-production min/typ/max ranges.
- A practical replacement transformer must be assessed in the complete amplifier context; limitations of a simplified model alone do not prove hardware incompatibility.

## Repository map

- `docs/PROJECT_BRIEF.md` — complete reference scope and deliverables
- `docs/AB763_ANALOG_RACK_BEHAVIORAL_ARCHITECTURE_DECISION_R0.1.md` — accepted hybrid analog rack behavioral-replica strategy
- `docs/DECISIONS.md` — binding decisions
- `docs/STATUS.md` — verified progress and blockers
- `docs/FULL_FACTORY_REFERENCE_SCOPE_DECISION_R0.1.md` — scope-change record
- `docs/VALIDATION_PROTOCOL.md` — verification sequence
- `docs/AB763_SEMICONDUCTOR_POWER_ARCHITECTURE_DECISION_R0.1.md` — tube-free product power architecture and common-rail selection rules
- `docs/AB763_V2B_CASCADE_DESIGN_BRIEF_R0.1.md` — cascaded V2B replacement targets and validation gates
- `docs/AB763_V2B_DISCRETE_CASCADE_C1_R0.1.md` — first physical 2N5088 cascade candidate and ngspice test plan
- `circuits/`, `models/`, `tests/`, `reports/`, `sources/` — implementation and evidence

## Safety

Tube amplifiers contain lethal voltages, including after power is removed. Physical work requires qualified personnel and appropriate discharge and measurement procedures.

## Separate Cab Sim / Mic Sim rack project

- `projects/cab-mic-rack-2u/` — independent 2U analog Cab Sim / Mic Sim proposal (eight signal cards plus a separate PSU card); its 12 V / ±12 V power concept is separate from the AB763 product's common-rail decision. See the project README for scope, unresolved inputs and release gates.
