# Analog Cab Sim / Mic Sim — rack 2U

**Status:** architecture proposal R0.1; not released for PCB fabrication or purchasing  
**Target enclosure:** 19-inch rack, 2U, external depth 260–270 mm  
**Base signal PCBs:** eight 60 × 90 mm cards  
**Cab Sim:** two cards, each carrying two electrically independent Cab Sim circuits (four channels total)  
**Power PCB:** one additional 60 × 90 mm board  
**Total:** 9 PCBs (8 signal + PSU)  

> This is an independent Cab Sim / Mic Sim subproject. It does not alter the canonical Fender Twin AB763 factory-reference circuits or their validation evidence in this repository.

## Repository context

The parent repository is primarily the Fender Twin Reverb AB763 reconstruction and its later semiconductor rack implementation. Its current main-branch documentation defines a common symmetric analog supply architecture with ±15 V as the baseline for that separate Twin product. This Cab/Mic rack request instead specifies 12 V single-supply bench operation and ±12 V rack operation. Keep the two power architectures and BOMs separate.

No existing Cab/Mic rack schematic, routed PCB, production BOM, or measured microphone transfer is currently indexed in the main-branch project documentation. Existing generic Cab Sim research must not be treated as a verified implementation of this rack.

## Card-count decision

Confirmed: **8 signal cards plus one separate PSU card**. The two Cab Sim cards each contain two complete, electrically independent Cab Sim circuits, giving four Cab channels without adding cards. Each circuit has its own input, filter network and output; they must not be electrically interconnected on the PCB. The MIC-A card similarly contains two independent microphone circuits: Shure SM57 emulation and Sennheiser MD 421 emulation. The ribbon microphone emulation remains on the separate MIC-RIBBON card.

## System overview

`Input connectors → input buffer → isolated/defined fan-out → selected Cab Sim channel (2 base / 4 expanded) → selected Mic voicing → selected manipulator → Output`

The detailed route matrix, bypass states, summing rules and control allocation remain open. MIC-A contains two electrically independent circuits: Shure SM57 emulation and Sennheiser MD 421 emulation. The two Cab cards each contain two electrically independent Cab circuits. MIC-RIBBON is a separate dedicated card. The exact routing matrix and simultaneous-operation policy remain open. No unselected input may be left floating.

## Modules

| Card | Qty | Function | Status |
|---|---:|---|---|
| IN-BUF | 1 | High-Z input, low-Z drive, defined branch isolation | architecture only |
| CAB | 2 | Analog cabinet/speaker-response shaping | transfer targets open |
| MIC | 2 | Mic response shaping; one branch includes ribbon-mic voicing and level trim | transfer targets open |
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

The toroid is in a separate steel-partitioned compartment, away from the input buffer, microphone cards (especially ribbon voicing), and high-impedance nodes. Secondary pairs are twisted and routed along the chassis perimeter, away from signal wiring. The steel partition may bond to protective chassis earth but must not touch the transformer winding insulation or any primary/secondary conductor.

The central fixing hardware must not create a conductive closed turn around the toroidal core. Use the manufacturer's approved insulated mounting kit and verify that the bolt, washers, top plate, chassis and cover cannot form a shorted turn. Provide a fused, insulated 230 V AC primary assembly and protective-earth bonding to the metal chassis. Vent openings require deburred edges and finger-safe placement.

## Design maturity

- Block architecture: **PROPOSED**
- Electrical schematics: **NOT DONE**
- Filter transfer targets: **NOT SPECIFIED**
- Mic/ribbon transfer targets: **NOT SPECIFIED**
- BOM: **PRELIMINARY / incomplete**
- PCB layout: **NOT DONE**
- Thermal, hum and EMC measurements: **NOT RUN**
- Mains safety verification: **NOT DONE**

## Required next gates

1. Confirm whether the intended total is 8 PCBs or 8 signal cards plus PSU.
2. Freeze the signal routing matrix and control allocation.
3. Define each Cab and Mic target transfer (magnitude, phase, level, source/load impedance).
4. Draw and simulate each card at its real supply mode and connected loading.
5. Freeze the PSU mode-jumper truth table and transformer/rectifier/regulator design.
6. Build one prototype card at a time; measure response, noise, headroom, clipping, crosstalk and hum pickup.
7. Only then release production BOM and PCB artwork.

All PCBs, including the low-voltage PSU PCB, are intended to be manufacturable by home thermotransfer. 230 V AC primary wiring, fuse and mains switch remain a separately insulated chassis harness and are **not routed on a home-etched PCB**.

See [ARCHITECTURE.md](ARCHITECTURE.md), [PCB_GUIDELINES.md](PCB_GUIDELINES.md), [BOM_PRELIMINARY.csv](BOM_PRELIMINARY.csv), [VALIDATION_PLAN.md](VALIDATION_PLAN.md), and [REFERENCES.md](REFERENCES.md).
