# MAINBOARD 1 → MAINBOARD 2 interface contract R0.2
Date: 2026-12-08
Supersedes R0.1 and all earlier inter-board maps that put CAB_SELECTED on MAINBOARD 1.

## Electrical interface

MAINBOARD 1 → MAINBOARD 2 carries exactly four conductors:
| MAINBOARD 1 J_PWR_OUT | Signal | MAINBOARD 2 destination |
|---|---|---|
| 1 | +12V | +12V rail |
| 2 | PWR_0V | power return |
| 3 | -12V | -12V rail |
| 4 | AGND | audio reference |

AGND is a separate audio-reference conductor and must not be merged with PWR_0V in the harness.

## Selected audio path — separate from inter-board harness

The external 1P8T CAB selector receives eight independent outputs from MAINBOARD 1. Its common CAB_SELECTED conductor runs directly from the external selector to the CAB audio input on MAINBOARD 2. It does not pass through MAINBOARD 1, does not occupy a ninth contact on J_SEL, and is not part of J_PWR_OUT.

The selector's audio reference is AGND, supplied to MAINBOARD 2 on the four-conductor inter-board harness above. MAINBOARD 2 therefore receives the selected CAB signal directly from the external selector plus the shared AGND reference.

## Prohibited connections

- No CAB_SELECTED conductor/contact on MAINBOARD 1.
- No MIC_OUT or system OUTPUT return to MAINBOARD 1.
- No duplicated CAB slot outputs or extra audio output connectors on MAINBOARD 1.
- No mixing AGND with PWR_0V.
