# BAJA CV30M1960A — reconstruction workspace

Status: Restore R0.4.2 — Gmail files downloaded and compared; they are duplicate early Rev.1 images, not the October 2018 corrected pair. **Not released for fabrication.**

## Scope
Reconstruct Bajaman's actual corrected CV30M1960A cabinet simulator as a single-sided, home-etched PCB. Do not reproduce Rev.1 literally: the author subsequently corrected the schematic and Vero implementation. The author-confirmed corrections are recorded in `RESTORE_R0.4_BAJAMAN_CHANGE_AUDIT.md`. No speculative circuit changes.

## User-supplied source material (Gmail attachments, 2026-12-09)
- `Baja CV30M1960A tube driven cabinet simulator rev 1 060418.GIF` — Rev.1 schematic.
- `Baja CV30M1960A speaker simulator rev 1 vero layout.png` — stripboard placement reference (640×577).
- `Baja CV30M1960A speaker simulator rev 1 vero cuts.png` — strip cuts reference (480×640).
- `Baja CV30M1960A speaker simulator rev 1 vero layout (1).png` — duplicate layout image (640×577); must be pixel-compared before treating as a revision.
- `IMG_3552.JPG` — prototype gutshot (369×640).
- `Новый точечный рисунок - копия.png` — partial drawing showing the 33 nF / 5.6 kΩ bias network and 25 kΩ control detail.

The user confirms no further PCB files are available from the forum account. The prototype is built on perfboard; the Vero layout/cuts are the only complete placement/routing references presently supplied.

## Known design facts from the supplied images
- Four dual op-amps, DIP-8 socketed. Bajaman's actual prototype used OPA2134; he explicitly approved TL072, NE5532 and LM833 as alternatives, with TL062 as a low-current option. The supplied Vero layout labels TL072, so preserve that as its documented build variant; do not claim the gutshot proves OPA2134 without a readable device marking.
- 26 strip rows (A–Z) × 19 columns in the supplied Vero layout.
- External connections shown: input, ground, +9 V, S2 pre out, S2 tube out, S2 common, XLR pin 3, XLR pin 2, level-pot connection.
- This is a stripboard layout, **not** a copper artwork for a conventional PCB. A new PCB must be independently routed and checked against a complete netlist.

## Revision policy
1. Transcribe the author-corrected schematic and confirmed final circuit into a pin-to-pin netlist; Rev.1 is only the starting historical document.
2. Compare corrected Vero layout/cuts and prototype gutshot against the corrected schematic; resolve every discrepancy.
3. Preserve only Bajaman-author-confirmed changes; keep suggestions from other participants separate and do not silently apply them.
4. Record each accepted change in `CHANGELOG.md` with its source post and rationale.
5. Route a single copper layer with through-hole components and DIP-8 sockets.
6. Run ERC/DRC and netlist equivalence checks. Check thermal-transfer clearances and print scale.
7. Only then generate fabrication PDFs and Gerbers.

## Explicit hold points
- Do not release a fabrication PDF until the schematic transcription and netlist are complete and independently checked.
- Do not silently change the op-amp type, supply voltage, LED resistor, or filter values based on unverified earlier summaries.
- Verify every claimed forum correction against the actual author post and schematic before applying it.
- Board dimensions and connector footprints are not yet frozen.

## Intended deliverables
- `hardware/BAJA_CV30M1960A/BAJA_CV30M1960A.kicad_sch`
- `hardware/BAJA_CV30M1960A/BAJA_CV30M1960A.kicad_pcb`
- `docs/BAJA_CV30M1960A_LAYOUT.pdf`
- `fab/BAJA_CV30M1960A_COPPER_1to1_MIRRORED.pdf`
- BOM, drill drawing, DRC report, and Gerbers.

Restore checkpoints: `restore/baja-r0.4`, `restore/baja-r0.4-mod`, `restore/baja-r0.4.1`, and `restore/baja-r0.4.2-gmail-verified`. Gmail attachment verification is documented in `GMAIL_ATTACHMENT_VERIFICATION_R0.4.2.md`; the received images are byte-identical to earlier Rev.1 files, so the October 2018 corrected Vero layout/cuts are still missing. Earlier R03 geometry is not fabrication-ready.