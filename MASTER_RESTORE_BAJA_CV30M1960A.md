# MASTER RESTORE — BAJA CV30M1960A — 2026-12-09 16:08 CET

## Project identity — absolute
BAJA CV30M1960A is a **tube-driven guitar speaker cabinet simulator** (speaker/cabinet response shaping plus tube-output-response simulation). It is NOT a tube speaker cabinet, NOT a guitar amplifier, NOT the Baja Reactor design, and NOT Fender Twin Reverb / AB763.

The phrase “tube driven” describes the simulated/processed guitar signal response. There is no loudspeaker cabinet containing vacuum tubes. Never call this a “lamp column”.

## Repository / branch
- Repository: https://github.com/miloszcichecki/Cucumber---peeling
- Active branch: `baja/cv30m1960a-r0.1`
- Restore parent commit: `12b566177369b8564530c8a4949c249a797b9157`
- Restore branch: `restore/baja-master-20261209-1608`

## Source of truth
Use only the original BAJA CV30M1960A Rev.1 materials supplied by the user:
- Original Rev.1 schematic image: `Baja CV30M1960A tube driven cabinet simulator rev 1 060418.GIF`
- Original Vero component layout: `Baja CV30M1960A speaker simulator rev 1 vero layout (1).png`
- Original Vero copper cuts: `Baja CV30M1960A speaker simulator rev 1 vero cuts.png`
- Prototype gutshot: `IMG_3552.JPG`
- Detail image of the 25k control / 33n / 5k6 network: `Новый точечный рисунок - копия.png`

## Hard constraints
- Keep BAJA completely separate from Fender / Twin Reverb / AB763 and from BAJA REACTOR.
- Preserve the original published circuit unless an author-confirmed correction is proven from the original forum post.
- THT parts, DIP-8 sockets for TL072, one-sided home-etchable PCB preferred.
- Do not silently substitute components, values, topology, or supply.
- Do not generate “ready to order” Gerbers/PDFs until schematic-to-board connectivity is verified.
- Keep restore checkpoints at each meaningful milestone and at least every five minutes during active work.

## Critical correction to prior assistant output
The earlier assistant described the project as a “lamp column” and also presented R03 transfer artifacts as more authoritative than they are. That was wrong.
- The R03 KiCad file is only a rough strip-row geometry sketch. It has no pads, footprints, schematic-linked nets, or proven connectivity. It is NOT a KiCad reconstruction of the actual Vero board and is NOT fabrication-ready.
- The R03 cut table was manually guessed and must NOT be used as a fabrication reference. Re-read the original cut-map image directly, determine all cut coordinates, then compare them against the component-side Vero layout.
- R03 PDF links previously shown in chat were not verified in the working filesystem. Do not rely on them.
- The preliminary BOM and any claimed forum corrections remain unverified until traced to the original source.

## Circuit facts visible in the supplied Rev.1 schematic
- Four TL072 dual op-amps (IC1–IC4, sections a/b).
- Input JFET shown as 2SK117; source schematic text says a small-signal N-channel JFET should work.
- Supply shown as +9 V single supply with virtual bias nodes.
- S1 3PDT true-bypass footswitch; S2 SPDT mini-toggle selecting preamp/tube-output response path.
- Balanced record output on XLR-M3, pins 2 and 3, with two 220uF coupling capacitors shown.
- Output level control 100kB.
- Schematic shows 1M5 input resistor, LED 1k5, 6k8/33n mid section; any revisions require source verification.

## Required next engineering sequence
1. Digitize schematic as an actual KiCad schematic: every symbol pin and net label, using exact reference/value annotations.
2. Build a machine-readable netlist and cross-check all op-amp pin numbers, JFET pins, bypass/selector wiring, XLR balanced output, virtual bias and power.
3. Independently transcribe original Vero layout and cut-map from pixels. No guessed cut schedule.
4. Compare the Vero topology with the schematic netlist; log discrepancies.
5. Route a compact one-sided THT PCB, keeping the four TL072 in DIP-8 sockets.
6. Run ERC/DRC and netlist equivalence. Inspect clearances, copper bridges, drill sizes and thermal-transfer output.
7. Only then create fabrication PDFs, drill map, BOM and Gerbers.

## Checkpoint discipline
Create a new `restore/baja-master-YYYYMMDD-HHMM` branch at every significant milestone and at least every five minutes of active work. Never overwrite or force-push a restore branch. Update this master restore document with the newest verified state.


## Current continuation state — Vero source recheck (2026-12-09)

Latest continuation branch: `restore/baja-master-20261209-2048-vero-source-audit` (branched from `restore/baja-master-20261209-2110`).

The original component-side Vero layout and cuts images were recovered again from the user's Gmail attachments and visually inspected. The cut map was re-transcribed into:
- `hardware/BAJA_CV30M1960A/R043_VERO_CUT_COORDINATES_SOURCE_RECHECK.csv`
- `hardware/BAJA_CV30M1960A/R043_VERO_STRIP_SEGMENTS_DERIVED.csv`
- `hardware/BAJA_CV30M1960A/R043_VERO_SOURCE_RECHECK_2048.md`

Verified source cuts (31): A16, B10, D14, E8, F8, G9, H8, H12, H17, I5, J4, K8, K14, L8, M8, N8, P11, P17, Q8, R8, S8, S13, T8, U13, W8, X9, Y9, Y15, Z4, Z8, Z13. Derived strip continuity is 57 separate copper segments over rows A–Z.

Important: the register-derived `R043_REGISTER_DERIVED_R1.net` and the placement-only THT PCB are NOT manufacturing data. The register-to-pad CSV equality check is structural only and does not prove electrical connectivity. Do not route a fabricated PCB from that export.

Next task is the independent component-lead-to-hole crosswalk from the original component-side Vero layout, followed by strip-segment connectivity and comparison against the corrected Rev.1 schematic. Only after resolving mismatches should a native KiCad schematic/netlist and true single-sided PCB routing be produced.
