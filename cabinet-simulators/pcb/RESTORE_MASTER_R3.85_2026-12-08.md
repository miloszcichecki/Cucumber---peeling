# RESTORE MASTER R3.85 — 2026-12-08 — selector architecture correction

Repository: `miloszcichecki/Cucumber---peeling`  
Branch: `cab-fender-twin-bassman`  
Parent checkpoint: `e9172231ed473f6159a2ff14db635899635ac14f`  
Status: architecture/netlist correction committed; regeneration, routing, DRC and manufacturing release still pending. This is not a production release.

## Binding architecture correction

- Four physical CAB cards, one HONGQIWEI 805 16P socket per card.
- Each card contains two separate simulation circuits, named generically SIM_A and SIM_B at the system interface.
- Eight independent simulations total.
- Each card receives common conditioned CAB_INPUT on its two input contacts.
- Each card returns two separate output nets: SLOTn_SIM_A_OUT and SLOTn_SIM_B_OUT.
- External 1P8T selector selects exactly one of the eight outputs.
- Selector common CAB_SELECTED goes directly from MAINBOARD 1 to MAINBOARD 2.
- MAINBOARD 2 owns microphone processing/selection/manipulation, final output driver and system OUTPUT jack.
- No audio return from MAINBOARD 2 to MAINBOARD 1. Remove MIC_OUT and system OUTPUT connector from MAINBOARD 1.

## Corrections in this commit

- MAINBOARD_PAD_NETLIST_R0.2.csv uses generic SLOT1_SIM_A_OUT…SLOT4_SIM_B_OUT signal names; no global Twin/Bassman slot assumptions.
- validate_mainboard_pad_netlist_r02.py checks four cards × two independent outputs, selector ordering and one-way MAINBOARD 2 destination.
- generate_mainboard_placement_r02.py no longer places MAINBOARD 1 MIC return or system output connectors; J_MIC_IN is explicitly the MAINBOARD 2 input harness.
- MAINBOARD_SIGNAL_CHAIN_AND_CONNECTOR_DECISION_R0.2_2026-12-08.md is corrected to one-way board-to-board signal flow.
- MAINBOARD_4SLOT_SELECTOR_NETMAP_R0.1.md is replaced with the generic eight-simulation selector map.
- MAINBOARD_1_TO_MAINBOARD_2_INTERFACE_R0.1.md records the audio and power interconnect contract.

## Preserved decisions and constraints

- Four card slots; HONGQIWEI 805 16P selected; nominal 3.96 mm pitch and 5.04 mm opposing-row spacing model.
- ±12 V rails; AGND separate from PWR_0V.
- THT/socketed DIP only; single-sided F.Cu; no vias/B.Cu.
- External switches connect only to THT solder pads; no mounted panel switches or extra plug-in headers.
- Keep existing card-bank geometry and chassis envelope. Do not change settled circuit topologies or component values as part of this naming/architecture correction.
- CAB-FENDER and MAINBOARD remain not production-ready until full validation and complete manufacturing package are complete.

## Validation still required

1. Run the independent netlist validator and inspect all eight distinct output nets.
2. Regenerate MAINBOARD KiCad PCB from the corrected manifest.
3. Route all eight selector output nets as F.Cu copper; no loose-wire proposals or unapproved jumpers.
4. Run KiCad 9 DRC, F.Cu-only/no-via validation and connectivity checks; require zero unconnected nets.
5. Verify the one-way MAINBOARD 2 harness, power distribution, physical connector mating and external selector lug table.
6. Regenerate reports and a new full restore checkpoint from the same revision.

Do not present any current intermediate board as fabrication-ready.
