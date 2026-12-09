# BAJA CV30M1960A — source-to-register reconciliation, pass 2

Date: 2026-12-10
Authority: recovered Bajaman Rev.1 schematic GIF (3934 × 1076 px) and user's separate B25k correction graphic.
Scope: visual/electrical comparison against `R043_ACTIVE_PIN_NODE_REGISTER_DRAFT.csv`. This is not a PCB release.

## Structural checks on active register

- 172 endpoint rows, 68 unique references, 48 named nodes.
- 0 duplicate (reference, terminal) keys.
- 0 blank node assignments.
- Every 2-terminal R/C reference has two rows; IC1–IC4 each have eight; Q1 three; S1 nine; S2 three; P1/P2 three each; LED1 two; J1/J2 two; J3 three.
- Only singleton is S1 lug 9 / NC.
These are structural facts only and do not certify correct node assignments.

## Confirmed from original drawing

1. Input: S1a selects input jack vs ground; C01=1u couples switched input to Q1 gate; Q1 is 2SK117 source follower with drain +9V, gate biased to VBIAS by 1M, source returned by 100k to GND, C02=1u couples source to IC1 pin 3. Original drawing shows 1M5 input shunt, but author correction says omit it in final build; R31 remains DNP/open only if the optional restoration footprint is retained.
2. IC1a: non-inverting input is the C02-coupled PRE node; pin1 output, pin2 feedback; 10k || 330p feedback. Lower 3k3 / 27n bias branch is retained.
3. PRE/TUBE: PRE is IC1 pin3 node. IC1a output couples through C08=1u and R30=4k7 to the tube attenuation junction; R08=4k7 from that junction to VBIAS. S2 selects PRE or tube junction; common feeds C09=100n.
4. VBIAS: 10k/10k divider from +9V to GND, 1uF to GND, IC1b buffers the midpoint.
5. Filter: after S2/C09, R09=15k returns FILTER_IN to VBIAS; R10/R11 and C10/C11 form the first ladder into IC3a buffer.
6. IC3a output drives a 15k series element in the original Rev.1 drawing, then the 33n–5k6-to-VBIAS–33n mid network, then the 12k/12k ladder to IC4a. User correction graphic changes the mid network by adding P2=25kB rheostat across the 33n network, wiper strapped to the right/end node, and specifies a 12k series resistor after that node.
7. IC4a: 15k feedback in parallel with 22n–6k8–22n branch. Its output couples via C18=220n, R18=1k, C19=330n to IC4b buffer; R19=27k returns IC4b non-inverting input to VBIAS.
8. Output: IC4b output through C20=1u to IC3b non-inverting input; R20=100k to VBIAS. IC3b is buffer; IC2b is inverting leg about VBIAS using equal 10k input/feedback resistors. Each leg goes through 1k and 220uF to XLR pins 2/3; pin1 GND. No phantom power.
9. Orange LED and 1k5 series resistor switched by S1c; retain unless separate user-approved change.

## Blocking discrepancy — corrected B25k mid network

The separate correction image clearly shows:
- P2 left terminal connected to IC3A_OUT.
- P2 wiper strapped to its right/end terminal.
- The joined wiper/right terminal is the node at the right side of the 33n/5k6/33n mid-peaking network.
- A 12k series resistor follows that joined node toward the IC4a filter ladder.

But current active register says:
- R12.p1 = IC3A_OUT; R12.p2 = MID_IN.
- P2 pin1 = IC3A_OUT; P2 pin2/pin3 = MID_IN.
- R14.p1 = MID_IN; R14.p2 = IC4_N1.
- R15.p1 = IC4_N1; R15.p2 = IC4A_PLUS.

This currently places R12 directly in parallel with P2, contradicting the correction graphic, and the 12k post-pot resistor appears represented separately by R14. The series-resistor identity/value and the original 15k position must be reconciled against the complete original filter drawing and source numbering. Do NOT generate a native schematic or PCB from this mid-network portion until corrected. Proposed logical node distinction:
- `MID_POT_RIGHT`: joined P2 wiper and right/end lug.
- `MID_IN`: downstream side of the 12k series resistor, if retaining this name for the IC4 ladder input.
Then P2 pin2/pin3 = MID_POT_RIGHT; series 12k from MID_POT_RIGHT to MID_IN; no resistor should be directly across P2 unless specifically shown by source.

## Additional holds

- IC2a: active shaping stage; R29=10k || C07=330p feedback; never short pins 1 and 2.
- S2 physical model/pad numbering is not selected.
- P1/P2 exact physical part terminal orientation not selected.
- C23/C24 are 220uF; polarity cannot be guessed from this drawing. Need calculate DC operating point of both output legs before choosing polarized footprint orientation.
- Exact connector and board-mounted jack footprint choices remain open.
- R31 optional restoration position is open/DNP; never fit a 0R jumper across it.

## Decision

The register passes structural integrity, but the B25k correction is not correctly represented by its current node assignments. This is the first concrete electrical mismatch identified in pass 2. Resolve the mid-network node model, then continue with every remaining pin endpoint. No PCB placement/routing has been started on this clean branch; old Vero geometry and R045 are excluded.


## Fast cross-check against component inventory — correction to the interpretation above

A direct comparison with `R043_MASTER_COMPONENT_INVENTORY_DRAFT.csv` resolves one important point and sharpens the mismatch:
- Inventory explicitly labels **R12 = 12k**, "Mid-peaking network right-hand series resistor; supersedes 15k".
- Active pin register instead assigns R12 between `IC3A_OUT` and `MID_IN`, i.e. directly in parallel with P2. This cannot be accepted as correct without a source drawing showing that exact shunt.
- The correction graphic straps P2 wiper to its right lug. Therefore P2 pin2 and pin3 are one electrical terminal; that part is already represented correctly in the register.
- The register currently gives R14 (12k) from `MID_IN` to `IC4_N1`, while inventory calls R12 the post-mid-network series element. This indicates the reference-to-position mapping is inconsistent: R12 and R14 may have been interchanged or an upstream 15k position is missing from the register.
- Do not silently swap R12/R14: first identify the 15k position on the original Rev.1 drawing and establish which correction replaces it. The electrical node model needs an explicit pre-network node, mid-network right node, and post-network ladder node.

This replaces the earlier overly-specific proposed node interpretation. The reliable conclusion is the ref/value/location conflict; the exact repaired endpoint pair remains pending source-level tracing.


## Pass 3 — narrowed MID section using the exact endpoint rows

Exact register assignments:
- C12: `IC3A_OUT ↔ MID_N1` (33n)
- C13: `MID_N1 ↔ MID_IN` (33n)
- R13: `MID_N1 ↔ VBIAS` (5k6)
- P2: pin1=`IC3A_OUT`, pin2/pin3=`MID_IN` (wiper strapped to right lug)
- R12: `IC3A_OUT ↔ MID_IN` (12k)
- R14: `MID_IN ↔ IC4_N1` (12k)
- R15: `IC4_N1 ↔ IC4A_PLUS` (12k)

This confirms P2 is across the complete two-capacitor/5k6 mid network, which agrees with the correction image. It also confirms R12 is in parallel with that entire network, not the right-hand series resistor. Inventory labels R12 as the corrected right-hand series resistor, while the register puts R14 in that physical series position. Thus the strongest likely issue is a **reference designator/value-position mismatch**, not necessarily a missing node. The correction's "R12=12k replaces 15k" likely means the right-hand series position is R12; if so the register's R14 endpoint row and component identity must be reconciled, and the original 15k position must be located. Do not duplicate R12 in parallel or simply swap IDs without confirming source annotation.

The adjacent filter ladder is structurally represented as R14 + R15 (both 12k), with C14/C15 and IC4A input. Need source-level confirmation whether the correction intended R12 to replace the first or second 15k resistor, and whether the existing R14/R15 are the original ladder parts. This is the last MID blocker; the endpoint topology is now mapped explicitly above.


## User-requested R12/R14 resolution attempt — 2026-12-10 00:20 CET

The user is correct that the source drawing should settle this visually; do not keep deferring the issue as if the schematic were unavailable. The correction graphic establishes that R12 is the 12k right-hand series element after the MID rheostat. Accordingly the active register was updated in commit `b92ff557c88f3a4d5d6baf573dd08da908faca68` to place R12 between `MID_IN` and `IC4_N1`, removing its incorrect shunt assignment across IC3A_OUT–MID_IN.

**However, this exposes an additional duplicate-path conflict:** the existing R14 rows already place R14 between `MID_IN` and `IC4_N1`. Both R12 and R14 would now be parallel across the same nodes, while the component inventory still lists both as separate 12k resistors. This cannot be silently accepted. R14's actual location must be traced from the original full-resolution Rev.1 drawing; likely the old register has a reference-designator shift in this ladder. Do not treat commit b92ff55 as an electrically released netlist. It is a provisional correction to the R12 shunt error and explicitly leaves the R14 endpoint unresolved.

Native KiCad schematic generation and PCB routing remain on hold until the R14 position is read from the drawing and the remaining passive endpoint rows are independently checked. The generic THT library files are mechanical templates only, not a complete assigned footprint set.


## Pass 4 — R12/R14 resolved from source drawings
The full-resolution Rev.1 schematic and separate B25k correction image were re-opened. Corrected topology: P2 left terminal = IC3A_OUT; P2 wiper/right lug strapped = MID_POT_RIGHT; R12 12k is in series MID_POT_RIGHT -> MID_IN; R14 and R15 remain the next two 12k ladder elements MID_IN -> IC4_N1 -> IC4A_PLUS. C12/C13 are the 33nF series branch with R13=5k6 from their midpoint to VBIAS. The earlier apparent R12/R14 duplication came from conflating both sides of the series resistor into one node. Register and connectivity export corrected. This closes the MID ambiguity only; remaining endpoints still need independent validation.
