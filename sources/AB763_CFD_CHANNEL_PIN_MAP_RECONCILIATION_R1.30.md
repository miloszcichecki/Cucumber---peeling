# AB763 C-FD channel tube pin-map reconciliation — R1.30

**Date:** 2026-12-02  
**Branch:** main  
**Supersedes the provisional channel-pin candidate in R1.29.**

## Resolution

The R1.29 candidate that assigned the Normal and Vibrato first stages to pins 6/7/8 came from the independent Circuit Codex layout.yaml. A direct re-inspection of the factory C-FD layout sheet (the numbered V1/V2 socket drawings and their board-wire endpoints) does not support importing that assignment. The factory layout's channel socket wiring is consistent with the conventional channel allocation already recorded in R1.18:

- V1 Normal first/input triode: pin 1 plate, pin 2 grid, pin 3 cathode.
- V1 Normal second triode: pin 6 plate, pin 7 grid, pin 8 cathode.
- V2 Vibrato first/input triode: pin 1 plate, pin 2 grid, pin 3 cathode.
- V2 Vibrato second triode: pin 6 plate, pin 7 grid, pin 8 cathode.

This agrees with the primary schematic's stage order and the physical factory layout pin drawing. The independent Circuit Codex mapping of V1/V2 first-stage connections to pins 6/7/8 is **REJECTED for this project** unless a future higher-resolution primary source proves otherwise. Its heater mapping was already rejected separately and must not be used as authority.

## Corrected V1/V2 channel pin ledger

| Tube | Functional stage | Plate | Grid | Cathode | Connected components/nodes |
|---|---|---:|---:|---:|---|
| V1 7025 Normal | First/input | 1 | 2 | 3 | 100 kΩ plate load from D; input HIGH/LOW grid network; 1.5 kΩ / 25 µF cathode |
| V1 7025 Normal | Second | 6 | 7 | 8 | 100 kΩ plate load from D; Volume wiper to grid; shared node A cathode |
| V2 7025 Vibrato | First/input | 1 | 2 | 3 | 100 kΩ plate load from D; input HIGH/LOW grid network; 1.5 kΩ / 25 µF cathode |
| V2 7025 Vibrato | Second | 6 | 7 | 8 | 100 kΩ plate load from D; Volume wiper to grid; shared node A cathode |

## Treatment of the remaining R1.29 candidates

- V4 recovery/mix pin allocation, V3 paralleled reverb-driver pins, V5 oscillator/lamp-driver pins, and V6 PI pins remain subject to individual primary-layout endpoint verification. R1.29 did not close those.
- Do not use the Circuit Codex layout.yaml as a blanket pinout authority. It is a useful independent cross-check for topology and component routing, but its V1/V2 pin mapping conflicts with the factory layout reading and its heater declarations contain a known noval heater error.
- Keep the functional component/value traces from R1.18; this correction concerns physical triode-half allocation only.

## Status

- V1/V2 first/second stage physical triode allocation: **CLOSED TO FACTORY LAYOUT READING** as listed above.
- Circuit Codex V1/V2 alternate pin mapping: **REJECTED FOR THIS PROJECT**.
- V3–V6 physical pin endpoints: **OPEN / TO BE TRACED**.
- Heater wiring: **OPEN / INDEPENDENT LAYOUT DATA REJECTED**.
- Complete tube pin-to-net transcription: **INCOMPLETE**.
- Complete connected factory netlist: **NOT ASSEMBLED**.
- Full-reference ngspice validation: **NOT RUN**.
