# CAB-FENDER partitioned F.Cu routing — validation plan R0.1

Date: 2026-12-08  
Branch: cab-fender-twin-bassman  
Status: implementation committed; awaiting integrated CI validation.

## Net partition

The current exported CAB-FENDER DSN contains 64 nets:

- TWIN: 30 nets (T1_*, T2_*, T3_*, T4_*, TW_*, IN_TWIN).
- BASSMAN: 30 nets (B1_*, B2_*, B3_*, B4_*, BASS_*, B_INV_*, B_LP_*, B_SUM_*, IN_BASS).
- SHARED: 4 nets (+12V, -12V, PWR_0V, AGND).

The routing script performs three sequential passes in that order. Each pass exposes only its selected net's pad pins to Freerouting; the other nets retain their existing copper in the DSN as physical obstacles. After each successful SES import, the KiCad board is saved before exporting the next pass. The router is restricted to F.Cu with vias disabled.

## What #314 and #315 proved

Both runs completed as Actions jobs but did not import the first TWIN SES:

- The TWIN pass itself completed in 217.21 s and wrote a 32,378-byte SES.
- The router reported 16 remaining TWIN connections and 71 fixed trace/via clearance violations already present in the DSN input.
- The Python rollback path then failed because the backup filename ended with .kicad_pcb.pre_TWIN, which KiCad would not reload. Therefore Bassman and Shared were never attempted and the original board remained unchanged at 75 F.Cu tracks, 8 J1 edge findings and 174 unconnected pads.
- The backup now uses a filename ending in .kicad_pcb, and the original SES import exception is retained in the diagnostic output. The next CI run must establish whether SES import succeeds and, if not, report the actual cause.

## MAINBOARD jumper schedule

The slot-selector nets remain separate. Freerouting changes which slot-to-selector pairs remain open between runs; #313, #314 and #315 produced different five-pair DRC lists. A static CSV therefore cannot be trusted as the current schedule.

The workflow now runs generate_mainboard_wire_jumper_schedule.py immediately after MAINBOARD DRC. It:
- parses the fresh pad-to-pad DRC open pairs;
- checks both pads' coordinates and net names against the current KiCad board;
- calculates straight length and a 12 mm assembly allowance;
- writes the current CSV and a diagnostic report.

The generator and workflow integration are committed, but require validation in the next integrated CI run. Any track-dangling warning remains a separate issue and is not converted into a jumper row.

## Release gate

Neither board is fabrication-ready. Keep F.Cu-only copper, zero vias, no B.Cu tracks/zones, fixed footprints and the current connector geometry. Keep Twin and Bassman signal paths independent; only +12V, -12V, PWR_0V and AGND are shared. Do not close nets in documentation merely because a jumper proposal exists. Physical wire links require installation and continuity verification.
