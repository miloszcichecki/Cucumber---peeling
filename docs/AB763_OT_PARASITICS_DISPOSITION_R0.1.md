# AB763 OT parasitic research disposition — R0.1

**Date:** 2026-12-03  
**Repository/branch:** `miloszcichecki/Cucumber---peeling` / `main`  
**Disposition:** **CLOSED — N/A / NOT IDENTIFIABLE FROM AVAILABLE EVIDENCE**

## Decision

The project has no physical Fender Twin Reverb, original 125A29A transformer, Hammond 1750W replacement, or access to a representative unit for impedance/capacitance measurements. The original factory drawing and Hammond replacement datasheet do not publish the distributed winding and installation parasitics requested by the proposed measurement protocol.

Therefore the dedicated physical OT parasitic measurement task is closed as not measurable in this project. It is not a failed simulation, not a hardware test failure, and not a reason to block all subsequent work.

The file `AB763_OT_HF_PARASITICS_MEASUREMENT_PROTOCOL_R0.1.md` is retained only as a record of what would be required if a physical transformer later became available. It is not an active work order.

## Model boundary retained

Continue using the already documented Hammond 1750W replacement proxy for the electrical properties that are supported by its datasheet and prior SPICE calibration:
- 2,000 ohm CT : 4 ohm nominal impedance;
- 2.50 H primary inductance at 1 kHz / 1 V open circuit;
- 1.31 mH primary short-circuit leakage at 1 kHz / 1 V;
- 22.8 ohm full-primary DCR;
- 0.410 ohm secondary DCR;
- 100 W rating and published 70 Hz–15 kHz response statement.

Do not claim these are measured original Fender 125A29A production values. Do not invent C12, primary/secondary distributed capacitances, winding-to-core capacitance, lead capacitance, or population min/typ/max bounds. Do not add guessed capacitors to canonical or diagnostic decks merely to force a high-frequency Nyquist tail to close.

## Consequence for high-frequency NFB claims

The existing R0.3 NFB return-ratio measurement remains a valid numerical result for its stated SPICE proxy and fixture. Its 100 MHz endpoint remains above unity and its endpoint-closed Nyquist estimate remains unreliable. Therefore:
- do not claim a definitive physical Twin Reverb NFB stability PASS or FAIL from R0.3;
- do not interpret the 82.6 MHz crossing as a validated physical transformer resonance;
- keep the physical-hardware high-frequency NFB stability claim explicitly **UNVERIFIED / OUT OF MODEL SCOPE**;
- do not change NFB component values on the basis of that unclosed tail.

This limitation is accepted as a model boundary, not a project-wide blocker.

## Work that continues

Proceed with model-validation tasks that do not require unknown OT distributed capacitances. The next active gate is full-connected in-situ tube-model AC linearization. Existing evidence already shows close agreement at 100 Hz, 1 kHz and 10 kHz for the frozen-state VIBRATO fixture, but the acceptance gate remains OPEN because the evidence covers only three spot frequencies, one operating point and one small input level.

After that, continue with the remaining output-stage large-signal/model-limit checks, clearly separating conclusions supported by the CC0 tube model from physical amplifier claims.

## Related records

- `AB763_OT_HF_PARASITICS_RESEARCH_R0.1.md` — published data and missing parasitics.
- `AB763_OT_HF_PARASITICS_MEASUREMENT_PROTOCOL_R0.1.md` — archived hypothetical physical measurement procedure; not an active work order.
- `AB763_R0.7_VIBRATO_NFB_LOOP_R0.3.md` and `AB763_R0.7_VIBRATO_NFB_LOOP_RESULTS_R0.3.md` — measured-band NFB results and explicit high-frequency limitations.
- `AB763_R0.7_INSITU_AC_LINEARIZATION_DIAGNOSTIC_R0.1.md` and `AB763_R0.7_INSITU_FREQUENCY_EXTENSION_R0.1.md` — current next validation gate.
