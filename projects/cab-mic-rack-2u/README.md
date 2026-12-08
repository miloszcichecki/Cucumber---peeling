# Analog Cab Sim / Mic Sim — rack 2U

**Status:** architecture proposal R0.1; not released for PCB fabrication or purchasing\n\n> **Binding architecture decisions:** see [CAB_MIC_RACK_CANONICAL_DECISIONS_R3.53.md](CAB_MIC_RACK_CANONICAL_DECISIONS_R3.53.md). Where this older R0.1 overview conflicts with R3.53, the canonical R3.53 decision record takes precedence.  
**Target enclosure:** 19-inch rack, 2U, external depth 260–270 mm  
**Base signal PCBs:** eight 60 × 90 mm cards  
**Cab Sim:** two cards (CAB-FENDER and CAB-MARSHALL), each carrying two electrically independent Cab Sim circuits (four profiles total)  
**Power PCB:** one additional 60 × 90 mm board  
**Total:** 9 PCBs (8 signal + PSU)  

> This is an independent Cab Sim / Mic Sim subproject. It does not alter the canonical Fender Twin AB763 factory-reference circuits or their validation evidence in this repository.

## Repository context

The parent repository is primarily the Fender Twin Reverb AB763 reconstruction and its later semiconductor rack implementation. Its current main-branch documentation defines a common symmetric analog supply architecture with ±15 V as the baseline for that separate Twin product. This Cab/Mic rack request instead specifies 12 V single-supply bench operation and ±12 V rack operation. Keep the two power architectures and BOMs separate.

No existing Cab/Mic rack schematic, routed PCB, production BOM, or measured microphone transfer is currently indexed in the main-branch project documentation. Existing generic Cab Sim research must not be treated as a verified implementation of this rack.

## Card-count decision

Confirmed: **8 signal cards plus one separate PSU card**. CAB-FENDER is one 60 × 90 mm card with two independent simulations: Fender Twin Reverb 2×12 Jensen C12N and Tweed Bassman 5F6-A 4×10 Jensen P10R. CAB-MARSHALL is the second Cab card and will also carry two independent simulations. Each Cab circuit has its own input, filter network and output; no signal/filter nodes are shared between the two circuits on a card. The two MIC cards form one shared eight-voicing passive filter bank: four independent microphone networks per card. Both MANIP-A and MANIP-B can independently select any voicing from the shared bank, including selecting the same voicing simultaneously.

## System overview

`Input connectors → input buffer → isolated/defined fan-out → selected independent Cab profile → shared passive MIC bank (independent selectors for MAN-A and MAN-B) → position/axis manipulation → output`

The detailed route matrix, bypass states, summing rules and control allocation remain open. CAB-FENDER contains Twin Reverb 2×12 C12N and Tweed Bassman 5F6-A 4×10 P10R simulations. CAB-MARSHALL contains two independent Marshall cabinet profiles (to be specified). MIC-1 and MIC-2 each contain four independent passive microphone-response networks; they are shared by both manipulator selectors. MAN-A and MAN-B each select one microphone voicing independently and have independent continuous POSITION control and ON/OFF-AXIS switching. No unselected input may be left floating.

## Modules

| Card | Qty | Function | Status |
|---|---:|---|---|
| IN-BUF | 1 | High-Z input, low-Z drive, defined branch isolation | architecture only |
| CAB-FENDER / CAB-MARSHALL | 2 | Two independent analog cabinet/speaker simulations per card | CAB-FENDER references named; Marshall targets open |
| MIC-1 / MIC-2 | 2 | Shared bank of eight passive microphone-response networks, four per card; independently selectable by both manipulators | target curves and routing open |
| MANIP | 2 | TL074 quad-op-amp control/manipulation stages, shared V_REF, selectable supply reference mode | topology open |
| OUT | 1 | branch select/sum, master level, output drive | topology open |
| PSU | 1 | isolated transformer-derived linear rails; bench/rack supply selection | safety review required |

## Power modes

- **Bench:** nominal +12 V and 0 V single supply; analog signal stages requiring a midpoint reference use a buffered V_REF near +6 V.
- **Rack:** nominal +12 V / 0 V / −12 V rails; V_REF is 0 V.
- The negative supply selection and each manipulator's V_REF configuration must be explicit, keyed/labeled and checked against the exact TL074 pin supply connections.
- Any mode jumper is changed only with all power sources physically disconnected and capacitors discharged. Do not hot-switch.
- The exact 3-pin jumper circuit is not frozen until the PSU schematic proves that neither position can short a rail or apply the wrong polarity.

## Transformer compartment

The toroid is in a separate steel-partitioned compartment, away from the input buffer, both passive microphone-bank cards, and high-impedance nodes. Secondary pairs are twisted and routed along the chassis perimeter, away from signal wiring. The steel partition may bond to protective chassis earth but must not touch the transformer winding insulation or any primary/secondary conductor.

The central fixing hardware must not create a conductive closed turn around the toroidal core. Use the manufacturer's approved insulated mounting kit and verify that the bolt, washers, top plate, chassis and cover cannot form a shorted turn. Provide a fused, insulated 230 V AC primary assembly and protective-earth bonding to the metal chassis. Vent openings require deburred edges and finger-safe placement.

## Design maturity

- Block architecture: **PROPOSED**
- Electrical schematics: **NOT DONE**
- Filter transfer targets: **OPEN — free manufacturer driver curves identified; cabinet-only evidence and target extraction remain incomplete**
- Microphone response targets: **NOT SPECIFIED**
- BOM: **PRELIMINARY / incomplete**
- PCB layout: **NOT DONE**
- Thermal, hum and EMC measurements: **NOT RUN**
- Mains safety verification: **NOT DONE**

## Required next gates

1. Complete CAB-FENDER and CAB-MARSHALL profile target specifications.
2. Freeze the routing matrix and independent MAN-A/MAN-B controls.
3. Execute [TARGET_DATA_METHOD.md](TARGET_DATA_METHOD.md) using free sources only. CAB targets must contain speaker + cabinet only; microphone response and microphone POSITION / ON-AXIS / OFF-AXIS remain exclusively in the separate MIC subsystem.
4. Draw and simulate each card at its real supply mode and connected loading.
5. Freeze the PSU mode-jumper truth table and transformer/rectifier/regulator design.
6. Build one prototype card at a time; measure response, noise, headroom, clipping, crosstalk and hum pickup.
7. Only then release production BOM and PCB artwork.

All PCBs, including the low-voltage PSU PCB, are intended to be manufacturable by home thermotransfer. 230 V AC primary wiring, fuse and mains switch remain a separately insulated chassis harness and are **not routed on a home-etched PCB**.

Cab-specific design detail: [CAB_FENDER_2X_SIM_SPEC.md](CAB_FENDER_2X_SIM_SPEC.md).

Evidence-based target extraction method: [TARGET_DATA_METHOD.md](TARGET_DATA_METHOD.md).\n\nFree driver data: [DRIVER_BASELINE.csv](DRIVER_BASELINE.csv), [DRIVER_GRAPH_DIGITIZATION.csv](DRIVER_GRAPH_DIGITIZATION.csv), and [SOURCE_MANIFEST.csv](SOURCE_MANIFEST.csv). These are driver/IEC-baffle references only; [CABINET_GEOMETRY_BASELINE.csv](CABINET_GEOMETRY_BASELINE.csv) records provisional reproduction geometry. Cabinet-level targets remain OPEN and no microphone response is included.

See [ARCHITECTURE.md](ARCHITECTURE.md), [PCB_GUIDELINES.md](PCB_GUIDELINES.md), [BOM_PRELIMINARY.csv](BOM_PRELIMINARY.csv), [VALIDATION_PLAN.md](VALIDATION_PLAN.md), and [REFERENCES.md](REFERENCES.md).

 
**Geometry update:** replacement-baffle dimensions are now recorded for both CAB-FENDER profiles, with provenance and OPEN fields in [CABINET_GEOMETRY_MODEL.csv](CABINET_GEOMETRY_MODEL.csv). The derived 184.8 Hz Twin and 205.8 Hz Bassman values are width-only simple baffle-step midpoints, not measured cabinet response targets. Speaker-centre coordinates, rear openings and internal geometry remain OPEN.

 
**First array-level result:** the ideal coherent broadside sensitivity at 1 W total is 100.71 dB SPL / 1 m for 2×C12N and 100.22 dB SPL / 1 m for 4×P10R. These are ideal normalization references, not measured cabinet sensitivities. See [CABINET_ARRAY_BASELINE.csv](CABINET_ARRAY_BASELINE.csv). Cabinet frequency-response targets remain OPEN.


**Filter-design progress:** provisional 1 kHz-normalized driver curves are now available in [DRIVER_NORMALIZED_TARGET_PROVISIONAL.csv](DRIVER_NORMALIZED_TARGET_PROVISIONAL.csv). Initial synthesis is partitioned into LF, low-mid, presence and HF sections per independent CAB path; component values remain unapproved pending curve smoothing and source/load definition.

 
**P10R evidence update:** a current SICA/Jensen P10R frequency-response chart page has been located. The old 2011 P10R curve remains legacy-only until the current plotted trace is digitized and checked. See TARGET_DATA_METHOD.md and SOURCE_MANIFEST.csv.

 
**First calculated filter block:** independent second-order Sallen–Key driver-LF candidates are recorded in [CAB_DRIVER_HP_SYNTHESIS.csv](CAB_DRIVER_HP_SYNTHESIS.csv). C12N: 14.0 kΩ / 100 nF, Q-setting 10.2 kΩ / 10.0 kΩ, f0 113.68 Hz. P10R: 16.5 kΩ / 100 nF, Q-setting 13.8 kΩ / 10.0 kΩ, f0 96.46 Hz. These are driver-resonance blocks only, not complete cabinet simulations.

 
**LF tolerance and AC test:** full independent 64-corner analytical results are recorded in [CAB_DRIVER_HP_TOLERANCE.csv](CAB_DRIVER_HP_TOLERANCE.csv) and [CAB_DRIVER_HP_CORNER_AUDIT_R0.2.md](CAB_DRIVER_HP_CORNER_AUDIT_R0.2.md). The ideal-op-amp AC deck [CAB_DRIVER_HP_AC_TEST.cir](CAB_DRIVER_HP_AC_TEST.cir) now passes ngspice 45.2 nominal AC regression; see [CAB_DRIVER_HP_SPICE_AC_RESULTS_R0.1.md](CAB_DRIVER_HP_SPICE_AC_RESULTS_R0.1.md). This remains a driver-LF block test, not a complete cabinet validation.


## CAB-FENDER current engineering checkpoint

The P10R driver graph source has been corrected to the public Jensen/SICA 8 Ω sheet ZJ05051 dated 2015-01-30; its T/S data match the current Jensen 8 Ω P10R baseline. The 2011 P10R chart is retained as legacy-only and excluded from the current target. See [TARGET_DATA_METHOD.md](TARGET_DATA_METHOD.md), [DRIVER_GRAPH_DIGITIZATION.csv](DRIVER_GRAPH_DIGITIZATION.csv) and [SOURCE_MANIFEST.csv](SOURCE_MANIFEST.csv).

A first-order, explicitly provisional cabinet scenario is now generated reproducibly by [generate_cabinet_target_provisional.py](../../scripts/generate_cabinet_target_provisional.py) into [CABINET_TARGET_PROVISIONAL.csv](CABINET_TARGET_PROVISIONAL.csv). It applies a differential baffle-step approximation and a bounded open-back LF dipole scenario. The model is not a measured cabinet response; rear aperture, exact speaker coordinates, baffle flex and cabinet-only phase remain open. The next analog fit is documented in [CAB_FILTER_FIT_R0.1.md](CAB_FILTER_FIT_R0.1.md) and [CAB_FILTER_FIT_R0.1.csv](CAB_FILTER_FIT_R0.1.csv). No final RC values or fabrication release are approved.


Rounded HP1/HP2/LP4 component candidates and their isolated ngspice deck are recorded in [CAB_FILTER_RC_CANDIDATES_R0.1.csv](CAB_FILTER_RC_CANDIDATES_R0.1.csv), [CAB_FILTER_RC_CANDIDATES_R0.1.md](CAB_FILTER_RC_CANDIDATES_R0.1.md) and [CAB_FILTER_RC_CANDIDATE_AC_TEST.cir](CAB_FILTER_RC_CANDIDATE_AC_TEST.cir). These are section-level candidates only; the low-mid/presence contour, stage gain/headroom, actual op-amp model and full cascade validation remain open.


The rounded HP1/HP2/LP4 RC candidate sections now pass an independent ngspice 45.2 ideal-op-amp AC regression; see [CAB_FILTER_RC_CANDIDATE_SPICE_RESULTS_R0.1.md](CAB_FILTER_RC_CANDIDATE_SPICE_RESULTS_R0.1.md). This is only a section-level pass: low-mid/presence sections, complete cascade, real op-amp limits, tolerance corners and supply-mode checks remain open.


Current engineering checkpoint: [CAB_FENDER_PROGRESS_CHECKPOINT_R0.2.md](CAB_FENDER_PROGRESS_CHECKPOINT_R0.2.md). Release state remains NOT COMPLETE; see the checkpoint for exact PASS scope and blockers.
