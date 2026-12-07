# ACTIVE PROJECT STATE — CAB-FENDER PCB PAIR

**Current restore point:** `ACTIVE_RESTORE_POINT_R3.42_2026-12-07.md`

**Current scope authority:** `ACTIVE_PROJECT_SCOPE_AND_RELEASE_ORDER_R3.36.md`

**Repository:** `miloszcichecki/Cucumber---peeling`

**Branch:** `cab-fender-twin-bassman`

**Project HEAD after state-file commit:** update from the branch ref; do not infer from an older checkpoint.

## Immediate objective

Complete the first Fender Twin + Bassman dual cabinet card PCB and the matching cabinet MAINBOARD/backplane PCB as a matched pair, with editable KiCad files and the complete fabrication/printing package. PSU PCB is out of current scope; power architecture is deferred.

## Parallel microphone workstream

The first microphone card contains Shure SM57 and Sennheiser MD 421 simulations, selectable one at a time. Stage 1 uses one selected cabinet, one selected microphone, and one manipulator. Stage 2 adds a second independent microphone channel and manipulator, with both channels receiving the selected cabinet signal and independently selecting SM57 or MD 421. This supports all four model pairings. Output routing remains open. See `microphone/MICROPHONE_CARD_SM57_MD421_CONCEPT_R0.1.md`.

Microphone discussions and design must not interrupt or silently alter the cabinet PCB release artifacts.

## Mandatory resume procedure

1. Read this file.
2. Read the one linked active restore point.
3. Read the scope authority.
4. Read only the source files listed in that restore point.
5. Continue from its numbered Next action.
6. Do not use older restore points as active specifications unless the current restore explicitly cites them.

## Release status

The cabinet PCB pair is **not yet fabrication-ready**. Native KiCad schematics/fully routed PCB, ERC/DRC, mechanical validation, drill files and mirrored etch artwork are still open. See R3.42 for detailed status.

## Version discipline

Create a new active restore point whenever a work package changes the authoritative design. Update this index to point to the newest checkpoint in the same work package. Preserve older restore points as immutable history.
