# BAJA CV30M1960A — normal copper PCB continuation

## Correct target (locked)
This workstream is for a newly routed, conventional, single-sided PCB with etched copper tracks. The Vero/stripboard drawings are reference evidence only; do not generate Vero/stripboard fabrication artwork as the deliverable.

- Home toner-transfer / etch process; one copper layer.
- Through-hole components only; four socketed DIP-8 TL072 packages.
- Wide +9 V and GND distribution, practical clearances for home etching.
- No SMD, no phantom power, no extra unapproved circuitry.
- Preserve the author-confirmed corrected circuit and all user-approved revisions.

## Intended deliverables
- Native KiCad schematic and PCB with real pads, nets and routed tracks.
- Single-sided copper artwork, mirrored 1:1 toner-transfer PDF.
- Gerber copper/outline and Excellon drill outputs.
- Component-side placement/assembly drawing, BOM, drill map, ERC/DRC reports.

## Verified / carried-forward design facts
- Q1 Toshiba 2SK117: pin 1 D to +9 V, pin 2 G, pin 3 S (package-specific; verify purchased package).
- IC1–IC4: TL072 DIP-8 sockets.
- S1 Taiway FS 3P-1: commons 2/5/8; effect 2-1, 5-4, 8-7; bypass 2-3, 5-6, 8-9; lug 9 NC.
- S2 logical PRE / COMMON / TUBE functions are known; exact physical switch footprint is not frozen.
- Balanced XLR output, pins 2 and 3; pin 1 ground. No phantom power.
- Author-confirmed removal of the 1M5 input shunt from final circuit.
- The adjustable mid network uses P2 25kB with wiper strapped to the MID_IN end; R12=12k per correction graphic.

## Engineering hold point — do not bypass
The existing 167-terminal normalized register and 67-reference inventory are drafts, not an electrically closed release netlist. Some passive assignments, electrolytic polarity, S2 physical pads, P1/P2 orientation, and full schematic-to-terminal reconciliation remain open. No tracks or fabrication files may be called production-ready until those are resolved and a KiCad ERC/DRC plus net-equivalence audit passes.

## Next work sequence
1. Complete passive-by-passive transcription against the full schematic and correction graphic.
2. Resolve remaining terminal and polarity ambiguities; freeze physical footprints only after exact parts are selected.
3. Build the native KiCad schematic, generate its native netlist and run ERC.
4. Place THT footprints for compact hand assembly, then route the actual single copper layer.
5. Run DRC, netlist equivalence and toner-transfer clearance checks.
6. Generate mirrored 1:1 copper PDF, Gerbers, Excellon drill, placement drawing and BOM.

## Branch note
This branch is the correct continuation for the conventional copper PCB. The separate branch `restore/baja-master-20261209-continue-cam` was mistakenly started for Vero reference artwork and is not the PCB design branch; do not merge it into the PCB deliverable.
