# BAJA CV30M1960A change log

## R0.4.2 — Gmail attachment verification
- Accessed the connected Gmail mailbox and downloaded the latest 15:25 UTC message's two Vero PNG attachments.
- Compared SHA-256 hashes and dimensions against the earlier 13:51 UTC message attachments: latest layout is byte-identical to both earlier Rev.1 layout copies; latest cuts is byte-identical to the earlier Rev.1 cuts image.
- Inspected the separate 33nF / 5k6 / 33nF detail image from the earlier message; it confirms the corrected mid-network and b25k control detail.
- Determined that the latest email does not contain the October 2018 corrected Vero layout/cuts. Its layout still shows historical 1M5 and its cuts are the earlier pattern.
- Added `GMAIL_ATTACHMENT_VERIFICATION_R0.4.2.md`; retained all files as historical source evidence. No fabrication release.
- Added `TL072_DIP8_PIN_MAP_R0.4.2.md` as the package-level pin reference for the four dual-op-amp sockets; circuit nets remain to be assigned from the corrected schematic.

## R0.4.1 — October 2018 corrected Vero source update
- Added Bajaman's 6 Oct 2018 correction: the earlier Vero cuts image had a mirroring error affecting the bottom six rows; he reposted corrected layout and cuts.
- Promoted the October 2018 corrected Vero/cuts pair above the earlier Rev.1 Vero image in the source hierarchy.
- Corrected earlier audit language: the two earlier layout images being pixel-identical does not establish that the early cuts image was the final/correct one.
- Marked the October 2018 corrected attachments as missing from the current repository and R03 KiCad transfer as non-fabrication geometry only.
- No fabricated netlist or unsafe PCB release created. Next required input: the actual October 2018 corrected layout and cuts image files, plus corrected schematic attachment, so the component and pad mapping can be transcribed without guessing.

## R0.4 MOD — source reconciliation continuation
- Created continuation restore branch `restore/baja-r0.4-mod` from the verified R0.4 checkpoint.
- Reconciled op-amp documentation: supplied Vero is TL072-labelled; Bajaman's prototype used OPA2134; TL072, NE5532 and LM833 are author-approved alternatives; TL062 is a low-current option.
- Added `R0.4_MOD_SOURCE_RECONCILIATION.md` with evidence hierarchy, locked corrections, electrical block transcription plan, and unresolved power/XLR/switch risks.
- Added Bajaman's 8 Apr filter targets (fc 5616.65 Hz, Q 1.43985, damping ratio 0.34726; expected peak limits) and 9 Apr clarification that TL072 simulations and OPA2134 prototype agree closely.
- Inspected R03 KiCad transfer: 56 copper segments, 0 footprints, 0 pads, 0 nets, 0 vias. It is geometry only, not a component PCB or fabrication-ready board.
- No fabricated netlist or speculative component-to-pin mapping was introduced.

## R0.4 — Bajaman correction audit / restore checkpoint
- Added `RESTORE_R0.4_BAJAMAN_CHANGE_AUDIT.md` with author-confirmed circuit corrections from the original Freestompboxes thread.
- Locked the corrected implementation: omit 1M5 input resistor; 5k6 (not 6k8) in the 33nF mid-notch network; 33k blue LED resistor; S2 PRE OUT to Vero row G; 2×4k7 tube-driven output divider.
- Recorded author-approved dual op-amp alternatives and the 18–30 V headroom recommendation as a verification item, not an unreviewed power-supply change.
- Explicitly excluded unconfirmed Greenback conversion suggestions from another participant.
- Re-inspected the supplied schematic, corrected detail drawing, Vero layout/cuts and prototype gutshot; confirmed the two Vero layout PNGs are pixel-identical duplicates.
- Updated `BOM_PRELIMINARY.md` to remove the omitted 1M5 and obsolete 1k5 LED value, distinguish the corrected 5k6 mid-notch resistor from the separate 6k8 network, and record op-amp alternatives.
- This is a source-audit checkpoint, not a fabrication release; complete KiCad netlist/routing and ERC/DRC remain outstanding.

## R0.3 — Vero topology transfer draft
- Added editable KiCad board copper strips and cut gaps derived from the supplied Rev.1 Vero cut map.
- Added mirrored 1:1 copper artwork and a 1:1 drill template in the R03 working package.
- No unverified electrical substitutions were introduced. The board has no assigned electrical nets and is not represented as a schematic-equivalent routed PCB.
- No Fender/Twin Reverb/AB763 files or content added.

## R0.1 — source intake
- Dedicated branch `baja/cv30m1960a-r0.1` created from `main`.
- Preserved source inventory and fabrication hold points.
