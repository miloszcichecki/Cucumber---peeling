# PCB SOURCE AUDIT — cabinet card + MAINBOARD preflight R0.1

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Input HEAD: `36197841dff5f3b7b5ea8278e08504f50fc5e730`
Purpose: identify hard source/CAD defects before producing any print artwork. This audit does not claim a PCB has been generated.

## 1. Manifest inventory — checked against the repository CSV

Source: `pcb/CAB_FENDER_CARD_R07_COMPONENT_NETLIST_R0.1.csv`.

The CSV contains 112 component rows:
- 67 R0.7 filter resistors R1–R67;
- one additional R68 configurable 0 Ω AGND/PWR_0V link;
- 26 signal capacitors C1–C26;
- 10 local 100 nF bypass capacitors C27–C36;
- two 10 µF bulk capacitors C37–C38;
- five TLE2074AIN quad op-amp packages U1–U5;
- one temporary 2×8 connector placeholder J1.

This agrees with the R0.8 BOM's 67 filter resistors + separate ground link, 26 signal capacitors, 10 bypass caps + 2 bulk caps and five quad op-amps. The selector/mainboard's U6 TLE2071AIP, R1=1 MΩ, its two bypass caps, two bulk caps and DIP8 socket are not part of this cabinet-card CSV and must be represented separately on MAINBOARD.

## 2. Blocking defect in the current placement generator

Source: `pcb/generate_cab_fender_placement.py`.

The current script must NOT be used as a fabrication generator:
1. It only creates a shelf-packed placement and zero copper tracks.
2. It sets the board to two copper layers despite the stated single-sided home-etch intent.
3. Its generic IC pin-map parser treats the channel-local pin labels A:1/A:2/A:3, B:1/B:2/B:3 etc. as physical package pad numbers. That is not a valid TLE2074AIN DIP14 mapping. It therefore cannot reliably assign all four amplifier sections to the correct physical DIP14 pads.
4. The manifest's J1 footprint is a generic 2×8 vertical pin socket, not a finished card-edge finger/contact geometry. It cannot be treated as a final edge connector footprint without an explicit mechanical decision.
5. The script does not check the 5 mm retention keepout, connector insertion geometry, actual signal-flow placement, routed track connectivity, jumpers, copper clearances, drill outputs or print mirroring.
6. It depends on KiCad's `pcbnew` module and standard footprint libraries. The current execution environment has neither `pcbnew` nor `kicad-cli`; no actual generated KiCad board or ERC/DRC report has been verified here.

Required action: replace the generator's IC mapping with an explicit TI TLE2074AIN DIP14 physical pin map, correct connector geometry, and a real routing/DRC workflow. Do not patch over the defect by assigning channel-local pin labels directly to package pad numbers.

## 3. Connector and ground interface checks still required

- Card interface is logically 2×8 with one active row and one NC row. The physical connector pitch/socket/contact shape is still a placeholder; 2.54 mm CAD datum must not be presented as a verified purchased part.
- Verify physical numbering for the chosen 2×8 socket and the card contacts as a mating pair; odd/even row numbering can differ from the logical 1–8 signal order.
- Verify +12V, -12V, PWR_0V and AGND pin numbering at both ends.
- The R68 0 Ω link is included in the CSV; do not omit it or create another unintended PWR_0V↔AGND bond on MAINBOARD.
- MAINBOARD must use the matching 3-position THT screw terminal for future ±12 V input: pin 1 +12V, pin 2 PWR_0V, pin 3 -12V. This is only an interface; PSU PCB design remains deferred.
- Confirm the 1P8T output-only selector throw/common mapping against the actual switch datasheet and physical terminal numbers before footprint/harness pinout freeze.

## 4. Board-level electrical checks before artwork

Cabinet card:
- Reconcile every fitted passive value and both ends of each passive against the authoritative R0.7 SPICE deck.
- Reconcile all 20 amplifier sections against the physical TLE2074AIN DIP14 pins: A=1/2/3, B=7/6/5, C=8/9/10, D=14/13/12; power pins 4=+12V and 11=-12V.
- Verify each bypass capacitor is local to the package and returns to PWR_0V.
- Check every signal-ground return remains AGND and R68 is the only intentional card-level AGND/PWR_0V link.
- Preserve the 5 mm top retention band as a real keepout on both faces.

MAINBOARD:
- Explicitly map the TLE2071AIP DIP8 physical pinout and socket.
- Build the four-slot backplane connector pin table from the same card pin assignment, not from connector pin-order assumptions.
- Map the eight module outputs to the eight 1P8T throws; U6 BUFFER_OUT is distributed to all eight inputs and is not connected to the selector.
- Verify no shared output buffer has been introduced and the 680 Ω isolators remain on the cabinet card.
- Verify screw-terminal pin order and adequate copper/contact ratings after the load budget is available.

## 5. Release rule

Do not produce final toner-transfer PDFs, drill files or claim fabrication readiness until:
- both schematics are complete and electrically checked;
- both PCBs are actually routed;
- all connector/package pin mappings are verified;
- ERC/DRC reports are generated in KiCad;
- single-sided jumpers, if any, are documented;
- artwork is exported at true 1:1 scale and mirror orientation is explicitly checked.

This audit intentionally blocks premature artwork release. It is not a rejection of the project; it is a correction to the current prototype so the first physical boards are not etched from an invalid pad mapping.


## Selector architecture revision — R0.2 (2026-12-08)
The user approved the output-only 1P8T architecture. U6 BUFFER_OUT is fanned out to all eight module input contacts; eight separate module outputs return to the 1P8T throws; the switch common feeds OUTPUT. Earlier 2P8T references in this audit are historical and superseded.
