> **Scope/status notice (2026-12-02): PARTIAL PI/OUTPUT PIN-TRACE WORKSHEET — NOT A FROZEN NETLIST.** This document records provisional functional topology and unresolved physical endpoints. It does not replace complete pin-to-net tracing of the factory PI, bias, four output tubes, OT, NFB, heater and speaker systems.

# AB763 PI and output-stage pin-trace worksheet R0.1

**Status:** source cross-check worksheet; not a frozen primary-source netlist. Factory C-FD remains authoritative. Independent Twin transcriptions are used only to detect omissions and suggest what must be verified.

## 1. V4B dry mix-driver input — newly explicit branch

The V4B grid node has three relevant factory connections:
- dry signal feed: 3.3 MΩ from the V2B dry node, with 10 pF in parallel;
- grid leak: 220 kΩ to ground;
- reverb-return feed: 470 kΩ from the reverb-recovery output coupling network.

The 470 kΩ reverb-return branch is not the same as the 500 pF reverb-send branch at the V2B dry node. They are separate branches at opposite ends of the reverb signal path. Excluding the reverb module requires explicitly deciding what to do with both:
- 500 pF send branch: loading at the V2B dry node;
- recovery output → 470 kΩ → V4B grid: loading and signal injection at the V4B grid node.

The reverb signal source must not be replaced by an invented signal. For the dry-only variant, compare at least:
1. complete factory-connected loading (reference diagnostic);
2. dry-only boundary with the reverb-return branch disconnected at the defined boundary;
3. a sensitivity case retaining only any source-side passive coupling/loading that is physically still present under the chosen boundary.

Measure V4B grid impedance, V4B DC operating point, gain/phase from V2B dry node to V4B plate, and frequency response. Do not select the variant until the actual C-FD source-side coupling and junction are traced.

## 2. V6 phase inverter — cross-checked functional topology

Independent Twin AB763 transcription describes:
- V6 as a 12AT7 long-tailed pair;
- driven triode plate load: 82 kΩ;
- feedback triode plate load: 100 kΩ;
- 470 Ω cathode link and 22 kΩ tail;
- both 1 MΩ grid returns referenced to the tail junction;
- 1 nF coupling into the driven PI grid;
- 100 nF coupling from the feedback network to the other PI grid;
- 100 nF coupling capacitors from both PI plates to the two output-stage phase buses;
- NFB divider: 820 Ω from OT secondary, 100 Ω to ground, returning the signal to the PI tail network.

This is a functional cross-check, not yet a pin-to-net certification against the factory C-FD drawing. The provisional physical section convention in this repository is:
- V6 section A = pins 1 plate, 2 grid, 3 cathode;
- V6 section B = pins 6 plate, 7 grid, 8 cathode.

**OPEN:** which physical section is the driven 82 kΩ side and which is the feedback 100 kΩ side; exact NFB and coupling-capacitor junctions; exact phase-bus destination of each PI output. These must be traced from the factory drawing image before netlist freeze.

## 3. Four-tube 6L6GC output stage

Cross-checked topology:
- four 6L6GC tubes in push-pull;
- two phase buses, each driving a pair of output tubes;
- one 220 kΩ grid-leak branch per phase bus to the fixed-bias rail;
- one 1.5 kΩ grid stopper per 6L6GC control grid (four total);
- one 470 Ω / 1 W screen resistor per 6L6GC screen grid (four total);
- plates connect to the two ends of the output-transformer primary; primary centre tap is fed from reservoir node A;
- cathodes return to chassis ground;
- 4 Ω speaker load on the secondary.

**OPEN:** physical left-to-right V7–V10 socket identity versus the two OT primary ends; exact PI output-to-phase-bus correspondence; factory bias adjust/balance wiring and exact bias rail connection; screen-supply node and heater wiring/phase. Do not infer these from generic 6L6 pinout or a generic AB763 layout.

## 4. Required evidence before closure

For each trace, capture:
- C-FD PDF page and image region;
- physical tube designation and pin number;
- component designator/value;
- source and destination net;
- source class (factory primary / layout / independent cross-check);
- confidence and unresolved ambiguity.

No item above is considered SPICE-validated. The current repository does not yet contain a complete scope-correct netlist or new ngspice test log.

## Sources

- Fender Twin Reverb AB763 C-FD factory schematic: https://img1.wsimg.com/blobby/go/1ea1afec-65fc-4884-8a57-feba2037cbeb/downloads/Fender-Twin-Reverb-AB763-Schematic.pdf
- Matching Fender C-FD layout: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf
- Independent Twin AB763 functional cross-check: https://circuitcodex.com/amps/ab763-twin/
- Independent Twin phase-inverter/output description: https://bench.swellamps.com/preamp-reverb-twin-1963/

