# AB763 physical implementation constraints — R0.1

**Date:** 2026-12-03  
**Repository:** `miloszcichecki/Cucumber---peeling`  
**Branch:** `main`  
**Decision status:** User-confirmed design constraints; binding for future circuit models, simulations, BOM, schematic and PCB work.

## 1. Tone stack / correction circuit

The Fender AB763 tone stack is a passive network and does not use a tube. Reproduce the original Fender topology and component interconnection directly. Do not redesign it as an active or simplified substitute.

Every original user control in this network must remain a real three-terminal potentiometer in the circuit:
- Treble;
- Bass;
- Mid;
- Volume, where present in the selected original channel topology.

Do not replace a potentiometer with a fixed resistor, a resistor divider frozen at one setting, or a collection of unrelated resistors. A simulation control must represent the actual physical potentiometer selected for the PCB, including its total resistance, taper, wiper connection and any relevant tolerance/contact characteristics. Sweeps must move the physical wiper parameter; they must not silently change the circuit into fixed-resistor variants.

## 2. PCB-realizable circuit only

The discrete replacement must contain only components that are intended to exist physically on the PCB or as explicitly specified external controls/connectors/loads.

Prohibited in the implemented signal path and in claimed validation results:
- ideal or behavioural substitute amplifiers, buffers, voltage sources or current sources that have no corresponding physical PCB component;
- dummy devices or placeholder transistor/diode/tube models used to make a stage appear functional;
- artificial resistors or loads standing in for controls or components that will physically be fitted;
- idealized potentiometers or fixed-resistor approximations in place of real potentiometers;
- measurement-only helper elements that alter the operating signal path or are presented as hardware.

Test fixtures may use instruments and non-invasive probes, but must not be confused with the circuit under test. If a temporary source or injection element is essential to a defined measurement, isolate it to the test fixture, document it, and demonstrate that it does not replace or alter a PCB component. Report hardware-circuit results separately from fixture-dependent results.

Each active and passive device used to validate the discrete design must map to a real, orderable or explicitly selected physical part. SPICE models must correspond to those selected parts or to documented, bounded models of their actual device family; they are not permission to insert a fictitious circuit element.

## 3. Physical potentiometers and controls

Potentiometers are physical components, not abstract control variables or fixed resistor substitutions. Before final validation, identify the intended component value, taper, terminal/wiper arrangement, tolerance and mounting/interface. Use a manufacturer model or a measured resistance-versus-rotation curve when available. If no adequate vendor model exists, construct a parameterized model from the selected physical potentiometer's documented/measured track and wiper behaviour, and clearly label the evidence level.

A potentiometer position may be swept in simulation only by moving the wiper of that same physical-component model. Do not infer that a sweep of fixed resistors is equivalent.

## 4. Inputs

Preserve two separate, functional guitar inputs labelled **NORMAL** and **HIGH**. Retain the original Fender input-network differences, including their input attenuation/impedance and jack switching behaviour, as applicable to the selected AB763 reference. Do not collapse them into one generic input or rename them as a single input with a software gain option.

Both inputs must be represented in the reference and in the final hardware interface. Validate each input at its actual connector boundary and with its real switching/contact topology.

## 5. Evidence and measurement discipline

Measure only the physical circuit being designed: the exact selected components, physical potentiometers, intended loads and actual PCB topology. A simulation result based on a nonphysical placeholder cannot close a design or validation gate.

For every proposed measurement, state:
1. which hardware/design decision depends on it;
2. what cannot be inferred from already accepted evidence;
3. the smallest test that resolves that uncertainty.

Do not repeat closed measurements or create exploratory sweeps that do not change a hardware decision. Keep original Fender reference measurements distinct from discrete-PCB measurements.

## 6. Secondary repository

The user has another private GitHub repository containing partial work that may be consulted only if a concrete implementation issue cannot be resolved from the current canonical repository and source evidence. It is an optional reference, not a dependency and not authority over the current project. Do not guess its repository name or contents; ask for/access it only when actually needed.

## 7. Acceptance rule

A block is not considered validated merely because a SPICE run converges or a transfer curve looks plausible. It must use the intended physical topology and parts, preserve the relevant loading and interfaces, and have evidence appropriate to the claim. Any unavoidable model limitation must be explicit and must not be disguised as a physical measurement.

These constraints supersede any earlier test deck or workflow that used fixed resistors instead of physical controls, fictitious/placeholder active devices, or non-PCB substitute elements for a claimed hardware result.
