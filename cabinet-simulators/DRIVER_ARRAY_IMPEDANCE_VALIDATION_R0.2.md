# CAB FENDER — driver-array ngspice validation R0.2

**Branch:** `cab-fender-twin-bassman`  
**Deck:** `cabinet-simulators/CAB_FENDER_DRIVER_ARRAYS_R0.2.cir`  
**Workflow:** [47700310866 — PASS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47700310866)  
**ngspice:** 45.2  
**Sweep:** AC decade, 100 points/decade, 10 Hz–100 kHz (401 points)

## Method

Each array is driven by a 1 A AC current source. Therefore the measured input voltage magnitude is numerically equal to the array impedance magnitude in ohms. The R0.2 deck measures the AC magnitude at 100 Hz, 1 kHz and 10 kHz for both arrays.

The GitHub Actions workflow independently checks all six ngspice values against the analytical complex-impedance calculation in `DRIVER_ARRAY_IMPEDANCE_CALCULATIONS_R0.1.md`. Acceptance threshold: relative error no greater than 0.3%.

## Results

| Array | Frequency | Analytical | ngspice 45.2 | Relative error |
|---|---:|---:|---:|---:|
| Twin 2×12 C12N | 100 Hz | 11.12357 Ω | 11.12357 Ω | 0.0000% |
| Twin 2×12 C12N | 1 kHz | 3.94829 Ω | 3.94829 Ω | 0.0001% |
| Twin 2×12 C12N | 10 kHz | 28.40674 Ω | 28.40674 Ω | 0.0000% |
| Bassman 4×10 P10R | 100 Hz | 11.38863 Ω | 11.38863 Ω | 0.0000% |
| Bassman 4×10 P10R | 1 kHz | 1.83469 Ω | 1.83469 Ω | 0.0002% |
| Bassman 4×10 P10R | 10 kHz | 8.63640 Ω | 8.63640 Ω | 0.0000% |

## Acceptance

- Deck parses and executes: **PASS**.
- 401-point AC sweep completes: **PASS**.
- Six impedance magnitudes agree with independent analytical calculations within 0.3%: **PASS**.
- This validates the electrical driver-array models only. It does **not** validate the acoustic cabinet response, enclosure/port, analog filter circuits, output level, or the final PCB.

## Evidence

- [GitHub Actions run 47700310866](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47700310866)
- [SPICE deck R0.2](../cabinet-simulators/CAB_FENDER_DRIVER_ARRAYS_R0.2.cir)
- [Analytical calculation R0.1](DRIVER_ARRAY_IMPEDANCE_CALCULATIONS_R0.1.md)
