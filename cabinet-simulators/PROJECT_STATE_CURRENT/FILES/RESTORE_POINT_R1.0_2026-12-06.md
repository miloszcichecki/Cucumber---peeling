# CAB FENDER — restore point R1.0 — 2026-12-06

**Branch:** `cab-fender-twin-bassman`  
**Parent HEAD before this restore commit:** `90e2544cc7c02478a57eb02f8ddb1f139f16a77a`  
**Previous restore:** `RESTORE_POINT_R0.9_2026-12-06.md`

## 1. Binding project scope

Exactly two independent cabinet-simulator paths:
1. Fender Twin Reverb 2×12, Jensen C12N, open-back LF dipole reference.
2. Tweed Bassman 5F6-A 4×10, Jensen P10R, provisional vented-box LF reference.

One central shared ±12 V / 0 V PSU/backplane. No microphone, room, axis, position, Marshall or other cabinet family.

## 2. Preserved electrical work

- R0.4 low-frequency networks remain unchanged.
- R0.6 remains the previous accepted restore point and source of LF reference data and provisional enclosure assumptions.
- R0.7/R0.8/R0.9 preserve the corrected 1 kHz-normalized PEQ fit, parallel MFB/dry/summer/LP2 topology, rounded component candidates, analytical checker, ngspice deck and workflow.
- Ideal-equation upper-band network remains analytically validated at 2,001 points from 20 Hz to 20 kHz:
  - Twin RMS error 0.118 dB, maximum 0.333 dB.
  - Bassman RMS error 0.184 dB, maximum 0.618 dB.
- Conditional +4 dBu output peaks remain 2.56 Vpk Twin and 2.23 Vpk Bassman. This is not a binding signal-level contract.

## 3. New quad-op-amp candidate review

New file:
- `cabinet-simulators/OPA1679_QUAD_OPAMP_CANDIDATE_REVIEW_R0.1.md`

Preferred candidate for macromodel evaluation: TI OPA1679IDR, quad SOIC-14, with five preassembled SOIC-14-to-DIP-14 adapters for the 20-channel design.

Datasheet facts: 16 MHz GBW, 9 V/µs slew, 4.5 nV/√Hz at 1 kHz, 2 mA/channel typical, rail-to-rail output, ±2.25 V to ±18 V dual-supply range, unity-gain stable. TI provides PSpice and TINA-TI model files. The model has NOT yet been downloaded or tested in ngspice. TI currently lists the SOIC-14 orderable as active production but its direct store shows out of stock; distributor availability is not checked.

**Decision:** preferred candidate only. Do not freeze OPA1679IDR in the BOM or PCB until the macromodel, loop stability and complete ±12 V loaded network pass.

## 4. Provisional five-package channel allocation

The 20 channels fit five quad packages:
- U1: Twin LF buffer, Twin LF HP2, Twin splitter buffer, Twin inverter.
- U2: Twin MFB T1–T4.
- U3: Twin summer, Twin LP2, Bassman LF MFB-1, Bassman LF MFB-2.
- U4: Bassman LF output buffer, Bassman inverter, Bassman MFB B1/B2.
- U5: Bassman MFB B3/B4, Bassman summer, Bassman LP2.

U3 contains two independent Twin channels and two independent Bassman channels. The signal nets remain separate; this is only package sharing. Physical pin assignment and layout remain open.

## 5. Current validation state

- **PASS — analytical ideal-network:** corrected PEQ and rounded parallel MFB/summer/LP2 equations.
- **PASS — provisional candidate screening:** OPA1679 datasheet supply range, CM range, output swing, GBW, slew, noise and channel count are compatible with the provisional ±12 V / +4 dBu stress arithmetic.
- **NOT RUN / NOT VERIFIED:** ngspice deck execution and remote Actions result.
- **NOT RUN:** OPA1679 PSpice/TINA model compatibility and real macromodel simulation.
- **NOT RUN:** actual loop gain/phase margin, high-Q MFB stability, capacitive-load behavior, noise, THD, transient, overload recovery, 1% R / 5% C corners and cross-channel coupling.
- **OPEN:** binding source/load and maximum input/output signal contract.
- **OPEN:** Bassman ported enclosure volume, port/end correction, port velocity and excursion.
- **NOT DONE:** final schematic, full THT BOM, 60 × 90 mm PCB, DRC, manufacturing package and prototype measurement.

## 6. Next mandatory work

1. Obtain the TI OPA167x model and verify its subcircuit name, pin order, directives and ngspice compatibility.
2. Run a standalone OPA1679 supply/closed-loop test, then insert the model into the full combined deck.
3. Check MFB and Sallen-Key loop stability, noise gain, phase margin and capacitive-load behavior.
4. Freeze source/load and maximum signal-level contracts, then re-run headroom and 1% R / 5% C corners.
5. Close the Bassman enclosure/port model.
6. Only after these gates pass, complete the two-path schematic, BOM, 60 × 90 mm PCB and manufacturing files.

**Release truth:** neither cabinet simulator is complete or fabrication-ready. No final BOM, schematic, PCB or manufacturing release exists at R1.0.
