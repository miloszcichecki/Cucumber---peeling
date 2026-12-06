# CAB-FENDER LF Sallen–Key ngspice AC results R0.1

**Scope:** only the two independent Fender branches on CAB-FENDER:
- CAB-F1 — Twin Reverb 2×12, Jensen C12N reference.
- CAB-F2 — Tweed Bassman 5F6-A 4×10, Jensen P10R reference.

No Marshall, other cabinet family, or MIC function is part of this test.

## Run evidence

- Workflow: [CAB-FENDER LF Sallen-Key AC smoke test](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47696105152)
- Branch: `feature/cab-mic-rack-2u`
- Testbench: `projects/cab-mic-rack-2u/CAB_DRIVER_HP_AC_TEST.cir`
- Simulator: ngspice 45.2
- AC sweep: 10 Hz–100 kHz, 100 points/decade, 401 data rows
- Source/load in testbench: 100 Ω / 100 kΩ
- Op amp: idealized VCVS, open-loop gain 10⁶; no real op-amp model.

**Result:** ngspice batch execution completed successfully; both independent output vectors were produced. The numerical regression checker passed on the same run, checking 100 Hz, 1 kHz, 10 kHz, both peak levels and peak frequencies. Explicit zero-DC source declarations are now used; no source-DC warnings remain.

## Measured candidate response

Values are absolute stage gain in dB for AC input = 1 V. They include the Sallen–Key non-inverting gain; they are not normalized cabinet SPL curves.

| Metric | CAB-F1 C12N | CAB-F2 P10R |
|---|---:|---:|
| Gain at 100 Hz | +4.820 dB | +11.859 dB |
| Gain at 1 kHz | +6.165 dB | +7.617 dB |
| Gain at 10 kHz | +6.109 dB | +7.552 dB |
| Maximum in sweep | +7.433 dB | +12.057 dB |
| Frequency of maximum | 158.49 Hz | 107.15 Hz |

The 1 kHz and 10 kHz gains approach the expected closed-loop passband gains of approximately 6.11 dB and 7.53 dB. The P10R candidate exhibits a substantially larger low-frequency peak, consistent with its higher intended Q.

## Interpretation

**What passed**
- The .cir deck parses and executes under ngspice 45.2.
- AC analysis returns 401 rows over the requested range.
- Both output vectors are present.
- The observed nominal response is consistent with the independent analytical nodal calculation to the precision of the printed AC sweep.

**What did not pass / remains open**
- This is not a pass for the final CAB-F1 or CAB-F2 cabinet simulation.
- The stage is still a driver-resonance high-pass candidate only.
- The idealized op amp does not establish real-device stability, noise, distortion, slew, headroom, or behavior on the intended +12 V / ±12 V supplies.
- Source and load assumptions have not yet been confirmed as the final rack interface.
- The tolerance-corner calculations are analytical; the current SPICE deck is nominal-only.
- No cabinet/baffle correction has been validated from cabinet-only evidence.

## Next step

Extend the testbench to parameterized R/C tolerance corners and a realistic active-device model only after the actual source/load and signal-level envelope are frozen. In parallel, keep the cabinet correction for each Fender enclosure explicitly OPEN; do not infer it from Fs/Qts or from the IEC-baffle driver graph alone.
