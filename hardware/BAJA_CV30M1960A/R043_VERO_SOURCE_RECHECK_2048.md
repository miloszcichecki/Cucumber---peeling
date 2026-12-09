# BAJA CV30M1960A — original Vero copper cut map recheck

Checkpoint branch: `restore/baja-master-20261209-2048-vero-source-audit`
Base: `restore/baja-master-20261209-2110`
Source images recovered from the user's Gmail attachments on 2026-12-09:
- `Baja CV30M1960A speaker simulator rev 1 vero cuts (1).png` (480×640)
- `Baja CV30M1960A speaker simulator rev 1 vero layout (2).png` (640×600)

Coordinates use row A–Z and hole column 1–19, as printed in the source graphic.

## Verified cuts
A16, B10, D14, E8, F8, G9, H8, H12, H17, I5, J4, K8, K14, L8, M8, N8, P11, P17, Q8, R8, S8, S13, T8, U13, W8, X9, Y9, Y15, Z4, Z8, Z13

Count: 31 cuts.

## Derived strip continuity
Each cut removes/isolate the copper at the marked hole coordinate; that cut hole is excluded from both neighboring continuous copper intervals. The derived segment table has 57 continuous copper segments across 26 rows. Rows C, O and V have no cuts and each remains one continuous strip from hole 1 to 19.

## Files
- `R043_VERO_CUT_COORDINATES_SOURCE_RECHECK.csv`: one record per source cut.
- `R043_VERO_STRIP_SEGMENTS_DERIVED.csv`: copper continuity intervals derived from the cuts.

## Scope and next action
This closes only the source cut-map transcription and its row-segment derivation. It does NOT prove that every component lead in the component-side layout is on the intended hole/strip. Next step is a separate lead-by-lead crosswalk from the component layout image, then connected-component grouping of lead endpoints through the cut-defined strip segments, and comparison with the corrected electrical pin/node register.

Do not use the register-derived KiCad netlist or placement-only PCB as evidence that the physical Vero layout has been electrically verified. No final routed PCB, Gerbers, or fabrication PDFs are claimed at this checkpoint.
