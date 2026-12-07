# Cabinet PCB pre-CAD source audit R0.1

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Scope: source-manifest consistency only. This is not a PCB ERC/DRC or fabrication release.

## Daughtercard physical manifest

The corrected physical manifest was independently rechecked against the current validator's assertions.

- 112 component records and 112 unique reference designators.
- Counts: 68 resistors, 38 capacitors, 5 TLE2074AIN DIP14 ICs, 1 card-edge interface record.
- All passive records have exactly pads 1 and 2.
- U1–U5 each map DIP14 pins 1 through 14 exactly once.
- Every TLE2074AIN package maps pin 4 to +12V and pin 11 to -12V.
- J1 logical active-face mapping is 1=+12V, 2=-12V, 3=PWR_0V, 4=IN_TWIN, 5=TW_JACK, 6=IN_BASS, 7=BASS_JACK, 8=AGND.
- J1 logical opposite-face positions 9–16 are marked NC.
- Input/output endpoint checks pass for C1, C14, R33 and R67.
- 65 distinct net names occur in the manifest; every functional net has at least two mapped pad endpoints. The only one-endpoint name is the deliberate `NC` range on J1 opposite-face positions 9–16.

Result: **PASS — manifest consistency and endpoint-count audit**. This does not prove that the circuit values/topology are correct, that pads are correctly placed in a footprint, or that copper connects the pads.

## MAINBOARD four-slot interface map

- Four slot rows are present.
- Each Face A mapping is identical and matches +12V, -12V, PWR_0V, TWIN_IN, TWIN_OUT, BASSMAN_IN, BASSMAN_OUT, AGND.
- All eight Face B logical positions are NC for all four slots.
- Selector bus definition remains a separate functional connectivity specification; physical selector part and harness footprint are not frozen.

Result: **PASS — four-slot function map consistency**.

## Not verified / still blocking fabrication

- No native KiCad schematic or routed PCB source currently exists in the PCB source tree.
- HONGQIWEI 805 connector mechanical drawing, actual contact numbering/orientation, board thickness and card-edge pad geometry are not verified.
- MAINBOARD selector exact part, pinout and physical harness connector remain open.
- No copper routing or pad-to-net copper connectivity audit.
- No KiCad executable or pcbnew Python module is installed in this execution environment; ERC/DRC cannot be claimed.
- No drill files, mirrored 1:1 toner-transfer artwork, assembly drawings or fabrication package.

## Next PCB work package

Create the native editable schematic/PCB source pair for both boards from the audited net and physical pin manifests; keep all connector and switch footprints explicitly provisional until their exact mechanical/pin data are confirmed. Then route and audit copper, and run ERC/DRC in a real KiCad environment.
