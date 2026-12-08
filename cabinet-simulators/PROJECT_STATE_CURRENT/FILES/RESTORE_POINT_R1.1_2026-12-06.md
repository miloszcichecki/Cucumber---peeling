# CAB FENDER — restore point R1.1 — 2026-12-06

**Branch:** `cab-fender-twin-bassman`  
**Parent checkpoint:** R1.0 (`b5cc83106f3e9041fccce8fd4d07609b8c485069`)  
**Scope:** exactly two independent cabinet-simulator paths; no amplifier electronics, no microphone/room model, no additional cabinet families.

## 1. Binding scope retained from R1.0

1. CAB-F1: Fender Twin Reverb 2×12, two Jensen C12N in parallel, open-back LF dipole reference.
2. CAB-F2: Tweed Bassman 5F6-A 4×10, four Jensen P10R in parallel, provisional vented-box LF reference.
3. One shared central ±12 V / 0 V PSU/backplane; signal paths remain independent.
4. No mic, room, axis, position, Marshall or other cabinet family.
5. Preferred THT passives; any SOIC op amp is to be supplied on a preassembled THT adapter.

## 2. R1.0 correction made

The original upper-band ngspice deck contained:
`E_TW_SPLIT TW_SPLIT 0 TW_OUT 0 1e6`

This is a voltage-controlled source with gain 1,000,000 and grounded control-negative input, not a unity splitter buffer. It therefore did not represent the intended isolated unity-gain Twin signal path.

A new immutable deck was added:
- `cabinet-simulators/CAB_FENDER_PEQ_PARALLEL_AC_TEST_R0.2.cir`
- Corrected element: `E_TW_SPLIT TW_SPLIT 0 TW_OUT 0 1`
- Output raw file renamed to `CAB_FENDER_PEQ_PARALLEL_R0.2.raw`

Historical R0.1 deck remains unchanged.

## 3. Execution evidence

- GitHub Actions run [47706493847](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47706493847): **SUCCESS**.
- Analytical ideal-network checker completed successfully.
- ngspice batch execution of both R0.1 and corrected R0.2 decks completed successfully.
- Evidence artifact: [16011746122](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47706493847/artifacts/16011746122).

**Important qualification:** the workflow currently proves analytical checker pass and ngspice deck execution only. It does not yet parse and assert the ngspice measured transfer values against the independent analytical target. Do not call the corrected real-circuit response numerically validated yet. The deck still uses ideal voltage-controlled op amps.

## 4. Existing R1.0 results preserved

- Driver-array impedance R0.2: ngspice 45.2 PASS against independent analytical values at 100 Hz, 1 kHz and 10 kHz for both arrays (maximum stated relative error 0.0002%).
- Corrected upper-band ideal MFB/summer/LP2 network: 2,001-point analytical check PASS; Twin RMS/max error 0.118/0.333 dB; Bassman 0.184/0.618 dB.
- Conditional +4 dBu output peaks remain estimates only: 2.56 Vpk Twin and 2.23 Vpk Bassman.
- OPA1679IDR remains a preferred macromodel-evaluation candidate only, not a frozen BOM choice.
- Five quad packages / 20 channels remain a provisional channel allocation.
- No final schematic, released BOM, PCB, or fabrication package exists.

## 5. Next mandatory work — continue here

1. Obtain the TI OPA167x PSpice model (SBOMAC3E) or TINA model and inspect its subcircuit name, pin order, directives and behavioral constructs; convert only what is required for ngspice while preserving model provenance.
2. Build standalone OPA1679 tests on ±12 V: supply current, follower, inverter, closed-loop gain, output swing and AC response. Confirm the quad pin mapping.
3. Replace ideal op amps in a separate R0.3 integration deck; retain R0.2 unchanged as the corrected ideal reference.
4. Add numeric assertions to CI: compare measured complex transfer against the ideal analytical target and record gain/phase at all selected checkpoints.
5. Evaluate each MFB branch and Sallen-Key LP2 for noise gain, loop gain, phase margin, capacitive-load stability, clipping and recovery.
6. Run realistic 1% resistor / 5% capacitor corners and paired mismatch separately for Twin and Bassman; quantify cross-coupling through shared rails and package U3.
7. Close Bassman enclosure volume, port/end correction, port velocity and excursion; until then the vented-box LF target remains provisional.
8. Freeze source/load and maximum signal-level contracts before final headroom conclusions.
9. Only after these gates pass, complete separate signal-path schematics, THT BOM, 60 × 90 mm PCB, DRC and manufacturing files.

## 6. Release truth

Both cabinet paths remain **INCOMPLETE / NOT FABRICATION READY**. R1.1 records a corrected ideal splitter deck and successful execution, not a real-op-amp validation or finished pair of cabinet simulators.
