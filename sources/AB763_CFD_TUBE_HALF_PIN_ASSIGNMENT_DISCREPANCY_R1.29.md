# AB763 C-FD tube-section physical pin assignment discrepancy audit — R1.29

**Date:** 2026-12-02  
**Branch:** main  
**Purpose:** prevent an unverified triode-half naming assumption from entering the canonical netlist.

## Finding

The earlier R1.18 channel trace labels the first gain stage of V1 and V2 as triode A (pins 1/2/3) and the second stage as triode B (pins 6/7/8). An independent terminal-level reconstruction of the C-FD layout assigns the opposite physical halves for both channel tubes:

- V1 Normal first/input stage: pins 6 (plate), 7 (grid), 8 (cathode); second stage: pins 1 (plate), 2 (grid), 3 (cathode).
- V2 Vibrato first/input stage: pins 6 (plate), 7 (grid), 8 (cathode); second stage: pins 1 (plate), 2 (grid), 3 (cathode).

The independent reconstruction explicitly states that it read the physical socket pin arrangement from the factory layout and records the relevant wiring runs:
- V2 pin 6 to first-stage 100 kΩ plate load; V2 pin 7 to Vibrato input jack; V2 pin 8 to first-stage cathode resistor.
- V2 pin 1 to second-stage 100 kΩ plate load and the 0.02 µF output; V2 pin 2 to Volume wiper; V2 pin 3 to shared cathode node [A].
- V1 has the same reversed-half allocation: pin 6 first-stage plate, pin 7 input, pin 8 cathode; pin 1 second-stage plate, pin 2 Volume wiper, pin 3 shared [A] cathode.

Reference: https://circuitcodex.com/amps/ab763-twin/ and its published layout data:
https://raw.githubusercontent.com/TheAnalogMaker/circuit-codex/main/amps/ab763-twin/layout.yaml

The factory C-FD schematic identifies the stage functions but does not print triode-half letters. The factory layout is therefore the primary authority for physical socket pins. The independent redraw is corroborating evidence, not sufficient by itself to silently overwrite the project pin register.

## Candidate physical pin map requiring primary-layout confirmation

| Bottle | Stage | Candidate plate | Candidate grid | Candidate cathode | Evidence state |
|---|---|---:|---:|---:|---|
| V1 7025 Normal | First/input | 6 | 7 | 8 | Cross-source candidate; primary pin-to-wire confirmation required |
| V1 7025 Normal | Second | 1 | 2 | 3 | Cross-source candidate; primary pin-to-wire confirmation required |
| V2 7025 Vibrato | First/input | 6 | 7 | 8 | Cross-source candidate; primary pin-to-wire confirmation required |
| V2 7025 Vibrato | Second | 1 | 2 | 3 | Cross-source candidate; primary pin-to-wire confirmation required |
| V4 7025 | Reverb recovery | 1 | 2 | 3 | Cross-source candidate; verify factory layout |
| V4 7025 | Dry/reverb mix driver | 6 | 7 | 8 | Cross-source candidate; verify factory layout |
| V3 12AT7 | Reverb driver, parallel | plates 1+6 | grids 2+7 | cathodes 3+8 | Cross-source candidate; verify factory layout |
| V5 12AX7 | Tremolo oscillator | 1 | 2 | 3 | Cross-source candidate; verify factory layout |
| V5 12AX7 | Neon lamp driver | 6 | 7 | 8 | Cross-source candidate; verify factory layout |
| V6 12AT7 | PI hot/driven half | 6 | 7 | 8 | Cross-source candidate; verify factory layout |
| V6 12AT7 | PI cold/feedback half | 1 | 2 | 3 | Cross-source candidate; verify factory layout |

## Required correction discipline

1. Do not treat A/B triode suffixes as synonymous with signal-path order. The factory sheet labels bottle identities and stage symbols; the socket layout determines which physical half serves each stage.
2. Keep R1.18's stage topology and component values, but regard its assignment of the first/second channel stages to A/B halves as **DISPUTED / NOT FROZEN**.
3. Do not change any canonical tube pin nets until each wire is visually followed from the actual numbered socket pin to its first component/junction on the factory C-FD layout.
4. The same check must be performed for V4, V3, V5 and V6; the table above is a candidate register, not a released pinout.
5. Heater wiring is excluded from this candidate table. The independent layout data has a previously detected heater-chain omission/incorrect noval pin declaration and must not be used as heater authority.

## Status

- Conflict between R1.18 triode-half naming and independent physical layout pin map: **FOUND**.
- V1/V2 A/B assignment: **DISPUTED; NOT FROZEN**.
- V3–V6 physical pin assignment: **CANDIDATE ONLY**.
- Factory primary-layout terminal-by-terminal verification: **OPEN**.
- Complete tube pin-to-net transcription: **INCOMPLETE**.
- Complete connected factory netlist: **NOT ASSEMBLED**.
- Full-reference ngspice validation: **NOT RUN**.
