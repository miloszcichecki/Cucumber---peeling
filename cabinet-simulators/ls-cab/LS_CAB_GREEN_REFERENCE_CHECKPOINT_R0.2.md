# LS-Cab — GREEN Mesa reference checkpoint R0.2

Date: 2026-12-09
Purpose: preserve the correctly interpreted target and the best currently tested component-swap candidate.
Repository: `miloszcichecki/Cucumber---peeling`

## Correct interpretation of the source graph

The user's target is the **green curve**, treated as the Mesa reference response.
The **white curve** is the response achieved by the LS-Cab author.
The optimization objective is therefore to make the simulated LS-Cab response follow the green reference, not to fit the white curve.

Earlier notes that selected the white Mesa curve as the optimization target inverted these roles. This checkpoint supersedes that interpretation.

## Best tested green-target candidate

The exhaustive 1,079-run component-value scan (ngspice 45.2, R1.6 9 V deck) includes this four-part substitution:

| Refdes | Original | Candidate |
|---|---:|---:|
| C7 | 4.7 nF | 1.5 nF |
| R15 | 10 kΩ | 39 kΩ |
| R8 | 6.8 kΩ | 1.8 kΩ |
| C29 | 470 pF | 220 pF |

Reported metrics for this candidate:
- Green target, 5–20 kHz RMS error: **0.624 dB**.
- White author-response curve, 5–20 kHz RMS error: **8.456 dB**.

This is the currently preferred candidate when the green curve is the reference. The three-part core without C29 is not the selected green-target candidate.

## Scope of changes

- Four existing components only; no new parts.
- No PCB redesign, no layout change, no trace change, no topology change.
- These are value substitutions at existing reference designators.
- Original R1.6 remains preserved.

## What has and has not been validated

Completed:
- 1,079 candidate ngspice AC runs at 9 V, including this four-part combination.
- Comparison against both digitized curves, with separate green-target and white-curve metrics.
- Candidate stored in this checkpoint.

Not completed:
- Full modified-candidate rerun at 12 V.
- Monte Carlo tolerance analysis for C7/R15/R8/C29.
- Transient/headroom/clipping and stability checks.
- Physical listening or acoustic measurement against a Mesa cabinet.

The curves originate from the author's build-document graph and its digitization. Microphone, position, axis, distance, room, measurement chain and exact cabinet/speaker revision are not fully documented. The result is a model fit to the green reference curve, not proof of acoustic identity.

## Reproducibility

Exhaustive Actions run:
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/48211578445

Source report:
`cabinet-simulators/ls-cab/LS_CAB_R1.6_EXHAUSTIVE_SWAP_SCAN_RESULTS.md`

The green-target four-part candidate above is the saved working direction for the next session. Do not silently substitute the three-part white-target winner.
