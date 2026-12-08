# ACTIVE RESTORE POINT R3.36 — correct PCB scope and release order

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Parent HEAD: `fddc909d9531ef92396fd6a286ff602dcc67a2e0`
This checkpoint is the authoritative continuation point. Older restore points are historical only unless explicitly referenced below.

## User instruction controlling this checkpoint

Finish the two cabinet-system PCBs as a matched pair:
1. Fender Twin + Bassman dual cabinet-simulation card;
2. cabinet MAINBOARD/backplane and selector interface.

Both must ultimately have all editable source and fabrication/printing files: schematics, PCB, BOM, placement, routing, ERC/DRC, drill data, true-scale copper artwork, mirrored toner-transfer artwork and assembly documentation.

Do not design the PSU PCB now. The supply architecture is deliberately deferred until the microphone card and manipulation/control boards are also developed. Preserve provisional ±12 V rail interfaces and the 3-pin screw terminal; do not select or buy a converter. A cabinet card or MAINBOARD alone is not considered the complete current deliverable: finish both together.

## Exact repository state

- Repository: `miloszcichecki/Cucumber---peeling`
- Branch: `cab-fender-twin-bassman`
- HEAD after R3.36 commit: recorded in `ACTIVE_PROJECT_STATE.md` and branch ref.
- Authoritative scope file: `cabinet-simulators/ACTIVE_PROJECT_SCOPE_AND_RELEASE_ORDER_R3.36.md`

## Current authoritative engineering inputs

Cabinet electrical design:
- `cabinet-simulators/device-validation/CAB_FENDER_FULL_CASCADE_AC_R0.7.cir`
- `cabinet-simulators/device-validation/CAB_FENDER_FULL_CASCADE_TLE2074_TI_R0.4.cir`
- `cabinet-simulators/pcb/CAB_FENDER_CARD_R07_COMPONENT_NETLIST_R0.1.csv`
- `cabinet-simulators/pcb/CAB_FENDER_CARD_PCB_PLACEMENT_AND_GROUND_PLAN_R0.1.md`
- `cabinet-simulators/CAB_FENDER_BOM_PRE_PCB_R0.8.md`
- `cabinet-simulators/CAB_FENDER_2X8_INTERFACE_AND_GROUNDING_R0.1.md`
- `cabinet-simulators/CAB_FENDER_PRE_PCB_SCHEMATIC_DEFINITION_R0.1.md`
- `cabinet-simulators/RESTORE_POINT_R3.35_2026-12-07.md`

MAINBOARD:
- `cabinet-simulators/pcb/MAINBOARD_CABINET_BACKPLANE_DESIGN_R0.1.md`
- `cabinet-simulators/CAB_FENDER_PRE_PCB_SCHEMATIC_DEFINITION_R0.1.md` sections 2, 5, 6, 7 and 10–11.

## Status — do not overstate

| Deliverable | Status |
|---|---|
| Twin/Bassman R0.7 nominal analytical response | PASS per R3.35 |
| Practical LF tolerance screen | PASS with Bassman spread disclosed per R3.35 |
| Full cascade ngspice / finite-device release validation | OPEN per R3.35 |
| Cabinet card component/net manifest | EXISTS; not a PCB |
| Cabinet card placement generator | EXISTS; prototype only |
| Cabinet card native schematic | NOT FOUND |
| Cabinet card fully routed native PCB | NOT FOUND |
| Cabinet card ERC/DRC | NOT RUN / NOT VERIFIED |
| MAINBOARD functional architecture | DEFINED PRELIMINARILY |
| MAINBOARD native schematic and routed PCB | NOT FOUND |
| MAINBOARD ERC/DRC | NOT RUN / NOT VERIFIED |
| 1:1 etch artwork / drill files for either board | NOT FOUND |
| PSU design | DEFERRED, NOT CURRENT TASK |
| Microphone and manipulation boards | FUTURE TASKS |

## Interface decisions to preserve

- PSU-to-MAINBOARD (future supply) is a 3-position THT screw terminal: 1=+12V, 2=PWR_0V, 3=-12V.
- Four physical cabinet-card slots; each dual card supports Twin and Bassman-like logical networks.
- One 2P8T break-before-make selector handles eight logical cabinet circuits.
- First card occupies logical positions 1 and 2; 3–8 are reserved/open.
- Card interface is logically 2×8 with one active row and one NC row, per interface note. Mechanical contact pitch/socket remains to be finalized from an actual part drawing before print release.
- Preserve R0.7 values and topology. Do not use rounded prose values instead of source netlist/deck.
- THT passive parts and DIP sockets.
- Keep AGND and PWR_0V distinct until a complete system star/ground review. Do not create a second unreviewed bond.
- Retain 680 Ω output isolators and no shared output buffer after selector.

## Important caution on current prototype

The existing `generate_cab_fender_placement.py` performs a simple shelf pack of footprints and writes an unrouted placement. It is not a valid placement/routing solution. It currently calls `setup.SetCopperLayerCount(2)` despite the single-sided home-etch design intent, and it does not route tracks. Do not call its output fabrication-ready or simply promote it to a release board. Replace or substantially revise it as part of the PCB work.

## Next action — continue here, not from scratch

1. Reconcile R0.7 deck, TI device deck, CSV manifest and BOM automatically; flag every component/pin/value mismatch.
2. Build the cabinet-card native schematic and board in KiCad-compatible source, using actual footprints and pin-number verification.
3. Place and route the cabinet card for the intended fabrication process; document wire jumpers if one-sided copper cannot route all nets.
4. Build MAINBOARD schematic/PCB as the matching four-slot backplane and selector/input-buffer board.
5. Check every connector pin, rail, audio net, ground bond, mounting datum and service clearance across both boards.
6. Run ERC/DRC in a KiCad-capable environment; resolve all relevant violations, export 1:1 print and drill files, and visually inspect print scale/mirroring.
7. Update BOM, assembly guide, file manifest and create R3.37 restore point only after actual artifacts are verified.

## Restore rule

A future conversation must first read `ACTIVE_PROJECT_STATE.md`, then the linked active restore point, then only the authoritative source files listed there. Do not reconstruct project state from chat memory or combine older revisions.
