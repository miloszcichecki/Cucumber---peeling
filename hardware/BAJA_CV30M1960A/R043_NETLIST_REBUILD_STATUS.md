# BAJA R0.4.3 — netlist rebuild status

Checkpoint: `restore/baja-master-20261209-1711`
Checkpoint commit: `dd8b4541246dbf0d81263b0d2f3c4176eb2a5c4f`

## Closed in this checkpoint
- Q1 Toshiba 2SK117 package lead numbers: 1=D, 2=G, 3=S.
- S1 Taiway Series FS 3P-1 lug numbers: commons 2/5/8; throws 1/3, 4/6, 7/9.
- S1 chosen pedal logic: effect = 2-1, 5-4, 8-7; bypass = 2-3, 5-6, 8-9; link lugs 3 and 6.
- S2 electrical role and corrected PRE connection to Vero row G.
- No phantom-power circuit is included or requested.

## Explicitly not closed
- S2 physical pads: exact toggle manufacturer/model is not in source; keep logical symbol pins only.
- Complete analog component-to-pin topology: must be re-traced from the corrected author schematic and checked against the corrected Vero layout and cuts. Do not rely on the previous generated candidate netlist as an authority; it contained guessed stage connections.
- Supply rail: preserve source evidence and reconcile the +9 V Vero reference against Bajaman's later 18–30 V headroom recommendation and component ratings before choosing final power.
- XLR: transcribe the balanced line-output connections from the schematic. No phantom power is to be generated or passed into the design.

## Next execution sequence
1. Trace corrected schematic signal chain block-by-block with image coordinates.
2. Independently transcribe each connection from Vero row/strip and cut map.
3. Build pin-to-node register with per-endpoint source/evidence and confidence.
4. Compare the two independently derived netlists; resolve mismatches before KiCad schematic.
5. Then assign all component footprints and route the one-sided THT PCB.

## Additional trace completed in checkpoint 2026-12-09 17:17

- Corrected S1a/S1b logic after tracing the schematic: S1a common is the circuit input and is grounded in bypass; S1b independently routes input jack directly to output jack in bypass. **Do not link S1 lugs 3 and 6.**
- Input/JFET block traced: IN_SW → C1 1u → Q1 gate; Q1 gate bias 1M to VBIAS; Q1 drain to +9V; source to 100k to GND and C2 1u to IC1a pin 3; IC1a pin 3 bias 1M to VBIAS.
- The 1M5 shunt is omitted per Bajaman's author-confirmed correction.
- Full evidence note: `R043_INPUT_JFET_BYPASS_TRACE.md`.

## Additional trace completed in checkpoint 2026-12-09 17:22

- IC1a/IC2a network traced from the schematic: IC1a pin 2 feedback uses 10k || 330p; 270n / 3k3 / 2n2 network feeds IC2a follower; IC2a pins 1-2 are tied; pin 3 has 1M to VBIAS.
- PRE is the JFET_OUT node (IC1a pin 3 / JFET coupling-capacitor output), **not IC1A_OUT**. Corrected S2 PRE path is row G.
- TUBE path is IC1A_OUT through 1uF and 4k7 to TUBE_ATTEN, with a second 4k7 from TUBE_ATTEN to VBIAS; S2 common then feeds the 100n tube-filter coupling capacitor.
- Trace: `R043_IC1A_IC2A_S2_TRACE.md`. This supersedes guessed IC1a/IC2a/S2 nodes in the earlier candidate netlist.

## Additional trace completed in checkpoint restore/baja-master-20261209-1732

- Added IC3a / IC4a filter and IC4b buffer trace from the supplied right-hand schematic crop.
- Confirmed visible values and order: 12k / 12k with 6n8 and 820p at IC3a input; IC3a output into 15k plus 33n–5k6-to-VBIAS–33n mid-emphasis network; IC4a input ladder 12k / 12k with 6n8 and 820p; IC4a output through 220n, then 330n into IC4b follower, with 1k feedback leg and 27k to VBIAS.
- IC4a 22n/22n feedback branch and the left-edge IC3a feedback return are only partially visible in the crop; deliberately left as hold points, not guessed.
- Trace file: `R043_IC3_IC4_FILTER_OUTPUT_TRACE.md`.

## Full-page source recovery and master audit

The original 3934×1076 Rev.1 schematic and both corrected Vero images have now been retrieved from the user's supplied email attachments and inspected. Use `R043_MASTER_NETLIST_STATUS.md` as the active source-of-truth status. Earlier partial traces have been corrected where full-page inspection revealed wrong claims. In particular, PRE OUT is IC1a pin 3, not the Q1 source node; IC2a is an active shaping stage, not a follower; S1a common is circuit input and its bypass throw is GND.
