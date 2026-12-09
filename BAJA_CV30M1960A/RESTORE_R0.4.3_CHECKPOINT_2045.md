# BAJA CV30M1960A — checkpoint 20:45 CET

Branch: `restore/baja-master-20261209-2045`
Parent: `restore/baja-master-20261209-2040`
Purpose: preserve the latest R0.4.3 electrical-assignment and placement drafts without promoting them to fabrication status.

## Verified artifacts at parent
- `BAJA_CV30M1960A_R043_THT_ELECTRICAL_ASSIGNMENT.kicad_pcb` — 37,821 bytes; prior audit states its pad/net assignment and track state must be independently checked.
- `BAJA_CV30M1960A_R043_THT_PLACEMENT_DRAFT.kicad_pcb` — updated placement draft, 39,975 bytes.
- `R043_PAD_TO_NET_ASSIGNMENT.csv` — expanded from the earlier 225-byte stub to a full terminal-to-net assignment table.
- `R043_ACTIVE_PIN_NODE_REGISTER_DRAFT.csv` — logical active endpoint register.
- `R043_MASTER_NETLIST_STATUS.md` — authoritative status and source corrections.

## Important electrical/source decisions
- No phantom power.
- XLR pins 2/3 are balanced AC-coupled line outputs; pin 1 is ground/shield.
- S1 Taiway 3PDT lug map is fixed; no link between lugs 3 and 6.
- Q1 Toshiba 2SK117 2-5F1D: 1=D, 2=G, 3=S.
- R31 optional 1M5 restoration pads: pad 1 IN_SW, pad 2 GND, DNP by default.
- S2 common is FILTER_SW; C09 connects FILTER_SW to FILTER_IN.
- User requires a newly routed single-sided THT PCB, not stripboard/vero geometry.

## Release blockers — do not fabricate
1. The pin/net CSV is a logical assignment draft, not proof of correct component-to-pin topology.
2. S2 physical switch model/pad numbering unresolved.
3. P1/P2 exact potentiometer models and terminal orientation unresolved.
4. J1/J2/J3 exact physical footprints unresolved.
5. C23/C24 electrolytic polarity and voltage rating require DC-bias confirmation.
6. Current PCB drafts must be parsed and checked for actual pad/net assignment, track connectivity, clearances and board outline; no DRC/ERC result has been established.
7. Complete schematic-to-PCB netlist equivalence has not been demonstrated.

## Next engineering action
Reconcile the expanded `R043_PAD_TO_NET_ASSIGNMENT.csv` against every footprint pad in the updated electrical-assignment PCB; identify unmatched/duplicate pads and missing nets. Then resolve physical footprints and generate an actual KiCad schematic/netlist before routing. No fabrication PDF/Gerber is authorized until these checks pass.

Checkpoint is a restore point only; it does not claim a completed netlist or production PCB.
