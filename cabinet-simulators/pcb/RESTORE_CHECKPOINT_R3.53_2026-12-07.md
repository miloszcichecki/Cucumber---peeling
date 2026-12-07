# Cabinet Simulator restore checkpoint R3.53 — 2026-12-07

Branch: `cab-fender-twin-bassman`
Current HEAD at checkpoint creation: `86d8a0465beeb0d5e706297f86d2baf60f8e455f`
Previous user checkpoint: R3.52

## User-confirmed connector procurement decision

- Use the Chinese HONGQIWEI 805 16P socket. EDAC is not physically purchasable in Poland for this build and is not a selected alternative.
- Procurement decision recorded in `cabinet-simulators/pcb/EDAC_805_SUBSTITUTION_COMPATIBILITY_DECISION_R0.1.md` (document revision R0.3).
- EDAC comparison remains archival only. Do not design around EDAC or change the PCB to suit it.
- HONGQIWEI seller listing reports 3.96 mm pitch, approx. 53 × 8.7 × 16.3 mm body and approx. 46 mm mounting-hole spacing. These are seller values, not a controlled drawing.
- Still required from the actual delivered 805: tail coordinates/row arrangement, contact numbering/orientation, tail dimensions/drill, mounting-hole diameter/datum, accepted card thickness, slot width, spring contact/engagement and insertion depth.
- Do not freeze the final footprint or edge-contact copper until the physical sample is measured. The present J1 / four MAINBOARD slot footprints are placeholders.

## PCB status

Latest CAB-FENDER KiCad placement workflow run 47834280776 completed successfully; it regenerated and committed native KiCad placement sources. The current placement diagnostic files report:
- CAB-FENDER R0.7: 112 fitted/component footprints including J1 placeholder; 0 tracks, 0 vias; KiCad DRC reports 0 geometric violations and 226 unconnected pads.
- MAINBOARD 4-slot: 20 provisional footprints; 0 tracks, 0 vias; KiCad DRC reports 0 geometric violations and 55 unconnected pads.
- These are placement builds only. They are not routed boards, not a routing pass and not fabrication-ready.
- CAB-FENDER generator currently uses automatic MaxRects packing and does not yet satisfy the functional-zone placement plan. Replace with deliberate signal-flow zoning before final routing.
- MAINBOARD slot connectors and 2P8T selector harness remain placeholders. Selector isolation logic remains fixed: BUFFER_OUT → Pole 1 common → selected slot input; Pole 2 common → selected slot output. Never fan BUFFER_OUT to all cabinet inputs.

Useful current PCB sources:
- `cabinet-simulators/pcb/CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb`
- `cabinet-simulators/pcb/MAINBOARD_4SLOT_PLACEMENT_R0.1.kicad_pcb`
- `cabinet-simulators/pcb/CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv`
- `cabinet-simulators/pcb/MAINBOARD_PAD_NETLIST_R0.1.csv`
- `cabinet-simulators/pcb/CAB_FENDER_CARD_PCB_PLACEMENT_AND_GROUND_PLAN_R0.1.md`
- `cabinet-simulators/pcb/MAINBOARD_CABINET_BACKPLANE_DESIGN_R0.1.md`

## SM57 status

- Physical candidate decks exist for TLE2074AIN using TI SLOJ114 Level-2 model and OPA1656 using the ngspice-compatible dual wrapper.
- Existing SM57 regression run 47833507748 passed all prior workflow steps, including both physical MFB ngspice simulations.
- At +/-12 V, 310 ohm Thevenin source, 100 kohm load, previous physical AC results:
  - TLE2074: 20 Hz −16.7683 dB; 100 Hz −4.7115 dB; 1 kHz −0.1647 dB; 5.36 kHz +6.0565 dB; 10.513 kHz +3.3416 dB; 15 kHz −3.3943 dB; 18 kHz −5.3926 dB.
  - OPA1656: 1 kHz −0.1658 dB; 5.36 kHz +6.0507 dB; 10.513 kHz +3.3385 dB.
  - TLE2074 100 mVpk / 1 kHz transient: max +97.0348 mV, min −99.3207 mV.
- The previous CI only checked for measurement-name presence. This checkpoint adds a numerical A/B comparison:
  - OPA1656 deck now measures the same AC points as TLE2074 and runs the same 100 mVpk / 1 kHz transient.
  - `validate_sm57_opamp_ab.py` compares AC deltas at 20, 100, 1k, 5.36k, 10.513k, 15k, 18k (limit 0.15 dB) and transient extrema (limit 5%).
  - Workflow `sm57-validation.yml` invokes this numerical comparison after both physical simulations.
- New regression run 47836537418 is currently in progress at checkpoint creation. Do not claim the new A/B comparison passed until its final status and numerical validator step are checked.
- The measured response is consistent between op-amp models, but the complete SM57 design is not yet released: full headroom sweep, stability/transient ringing, noise integration and final response target correlation remain to be closed.

## Immediate next work

1. Confirm result of SM57 workflow run 47836537418 and repair any real numerical/model issue before claiming A/B pass.
2. Expand SM57 verification to headroom, stability/ringing and integrated noise; keep TLE2074AIN as the preferred candidate for now because it is already used in the speaker card, but do not freeze until those tests are complete.
3. Replace CAB-FENDER MaxRects placement with signal-flow functional zones per placement plan; retain blank F.SilkS and THT preference.
4. Continue MAINBOARD functional placement and copper planning, preserving four HONGQIWEI 805 sockets and the selector isolation contract.
5. Obtain/measure the actual Chinese 805 sample; then finalize connector footprint, daughtercard edge pads, MAINBOARD socket tails and coordinated backplane geometry.
6. Only after these gates, route copper, add documented wire links if single-sided, run ERC/DRC, and export 1:1 toner-transfer copper and drill files.

Do not restart completed source-level SM57 sweeps or previous CAB-FENDER/MAINBOARD netlist validation unless source inputs change. Do not call either PCB fabrication-ready at this checkpoint.
