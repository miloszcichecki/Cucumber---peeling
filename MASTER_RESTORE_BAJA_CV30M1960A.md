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


## R0.4.5 THT placement recovery — 2026-12-09 23:40 CET
- Correct active engineering source identified: `hardware/BAJA_CV30M1960A/BAJA_CV30M1960A_R045_THT_PLACEMENT.kicad_pcb` from `restore/baja-master-20261209-r045-component-pcb`, blob `7bdd37b1aac121b5d0854c6de4047c5ad8c6d14b`.
- The earlier chat incorrectly treated a separately imported `BAJA_CV30M1960A_R045_ROUTED_CANDIDATE.kicad_pcb` Library file as the R045 working PCB. Do not use that file as the active source; it is not the 39,707-byte R045 THT placement board.
- R045 source facts: 68 THT footprints, 172 pads, 48 named net definitions, zero copper segments, zero vias; 100 × 200 mm provisional outline.
- Programmatic comparison of all 172 PCB pad assignments against `R043_PAD_TO_NET_ASSIGNMENT.csv`: exact match, zero mismatches, zero extra/missing pads. This validates CSV-to-PCB parity only, not the underlying schematic correctness.
- R045 connector origins: S1 (40,121), S2 (72,121), P1 (62,121), P2 (85,121) mm. This removes the prior S1/S2 overlap and the earlier P1/P2 collision.
- Corrected placement still uses generic draft footprints and has no routed copper. No fabrication release.
- Actions #40 and #41 are routing attempts on the corrected placement. Earlier run #39 is stale (P1 at 88,121), failed DRC with 77 violations and 38 unconnected items; see `R045_PLACEMENT_AUDIT_20261209.md`.
- Current continuation checkpoint: `restore/baja-master-20261209-r045-placement-audit`.
