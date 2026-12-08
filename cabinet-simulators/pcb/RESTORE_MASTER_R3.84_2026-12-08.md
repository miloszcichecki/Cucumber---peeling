# RESTORE MASTER R3.84 — 2026-12-08 — clarification of card length and connector decisions

This note supplements R3.83 and preserves the user's already-made decisions. It does not release either PCB for manufacture.

## 1. CAB-FENDER geometry — next study

The current active CAB-FENDER placement candidate is 58 × 175 mm. The user reiterates that card height cannot be increased in the rack envelope, while filter routing is densely congested. Therefore the next geometry study must prioritize **increasing card length only**, keeping the constrained height fixed, unless measured routing evidence proves that length alone cannot solve the congestion.

Do not silently alter the board outline. First inspect the R0.7 placement and per-domain routing failures, determine how much additional length is actually required, and show the proposed revised outline and rack/card-bank consequences. Preserve the Twin and Bassman circuits as separate modules and the single-sided, THT, no-via requirement. Do not solve congestion by shrinking clearances, reducing track widths, or switching to two copper layers.

## 2. Connector decision — already selected; do not reopen procurement choice

The user's procurement choice is settled:
- HONGQIWEI 805 16P card-edge socket.
- Nominal contact pitch: 3.96 mm.
- Six sockets purchased/reported by user; four required on MAINBOARD and two spare.
- The project CAD/interface documents record a 5.04 mm opposing-row spacing model.
- Daughtercards use the common edge datum and vertical insertion from above.
- Eight active logical contacts are carried on the selected copper face, in this order: +12V, -12V, PWR_0V, TWIN_IN, TWIN_OUT, BASSMAN_IN, BASSMAN_OUT, AGND. The opposite contact face is NC in the current electrical contract.
- MAINBOARD has four matching card slots.
- Do not reopen EDAC as an alternative, do not switch connector family, and do not ask the user to repeat the selected pitch/row-spacing decisions.

Important distinction: **design/procurement decisions are not open**, but the production footprint still needs validation against the exact delivered HONGQIWEI part or its controlled mechanical drawing. This is dimensional/fit verification, not a new connector-selection exercise. Check actual contact numbering/orientation, spring/contact geometry, accepted 1.6 mm PCB thickness, insertion depth, tail/hole details and mounting datum against the purchased sample. The current CAD footprint is still marked placeholder because these physical details have not been independently evidenced in the repository; do not misstate this as the connector choice being undecided.

The 3.96 mm pitch and 5.04 mm opposing-row model are already recorded in:
- HONGQIWEI_805_CONNECTOR_DECISION_R0.1.md
- CAB_FENDER_J1_EDGE_CONTACT_DECISION_R0.2.md
- MAINBOARD_CARD_BANK_GEOMETRY_R0.2.md

## 3. Required correction to next status reports

When reporting connector status, say: "Selected HONGQIWEI 805 16P and nominal geometry retained; final production footprint awaits physical sample/drawing verification." Do not say "connector selection/spacing not decided."

When reporting CAB-FENDER geometry, say: "Keep the constrained card height fixed; investigate lengthening the 175 mm dimension to relieve filter-routing congestion." Do not treat increasing width or height as the default next move.

## 4. Current release gates remain

MAINBOARD still has three unconnected selector nets and unverified mechanical details, so it remains NOT production-ready. CAB-FENDER R0.7 still has routing congestion and 97 unconnected items in workflow #356, so it remains NOT production-ready. No provisional PCB/PDF/BOM is to be sent as a production package.


## 5. Authoritative user correction — supersedes obsolete procurement count

Recorded after the user reviewed the R3.84 text:
- The user has ordered **four** HONGQIWEI 805 16P sockets. The older statement that six were purchased (four plus two spares) is incorrect and is superseded. Do not repeat or design around a six-piece purchase.
- MAINBOARD is designed for exactly **four** speaker-card slots, one socket per card. No additional sockets are part of this design.
- Retain the already-set connector geometry: 3.96 mm contact pitch and 5.04 mm opposing-row spacing model. These are settled project inputs, not questions to reopen. The production mating footprint still needs dimensional verification against the actual delivered sockets, but that is verification of the selected part, not a request to choose a different connector or rediscover the spacing.
- Neither the LINE/INSTRUMENT selector nor the CAB selector is mounted on MAINBOARD. Both are external mechanical switches. MAINBOARD contains only clearly identified through-hole wire-solder pads for their contacts/signals; do not place switch footprints or plug-in headers as if the switches were mounted on the PCB.
- No physical controls/manipulators are to load or occupy MAINBOARD. The board carries the four daughtercard sockets and its required electronics only.
- These constraints are binding for generator scripts, KiCad PCB, netlist, mechanical drawing, BOM and validation. Any stale file saying six purchased, or showing on-board switch/header mounting, must be corrected rather than treated as current authority.


## 6. Explicit axis clarification — correction to assistant status wording

The approved CAB-FENDER outline is **58 mm high × 175 mm long** (58 × 175 mm). In the rack/card orientation, 58 mm is the constrained vertical height and 175 mm is the card length/depth dimension. The instruction to investigate lengthening applies only to the 175 mm dimension while retaining 58 mm height. Never describe 175 mm as card height. Do not treat 58 mm as approximate: it is the recorded target dimension in this restore checkpoint.
