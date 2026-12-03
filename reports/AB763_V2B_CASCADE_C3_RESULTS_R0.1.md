# AB763 V2B discrete cascade C3 — official-model execution review R0.1

**Date:** 2026-12-03  
**Workflow:** [47163038125 — FAILURE](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47163038125)  
**Run commit:** `1c2d39526f1dccdd4a2f5fa108593309fb4455c5`  
**Main checkpoint at review:** `83b093e2dc4c782b43516553928be39d170ba508`  
**Simulator:** ngspice 45.2; official Central 2N5088 / 2N5087 models  
**Disposition:** EXECUTION OF FOUR DECKS COMPLETED; C3 CANDIDATE NOT ACCEPTED

## Scope confirmation

The product target is the complete original Vibrato channel, including its original tremolo modulation behaviour, without the Normal-channel signal path, without audible spring-reverb transfer, and without a user Reverb control.

The accepted M-034 result is the governing dry-path boundary: Normal and reverb functional stages may be omitted only while their measured electrical loading is preserved by their accepted DC/small-signal equivalents. V3 and V4A reverb-stage loading remains represented; V4B dry Vibrato path, LDR/intensity path, MIX interaction and downstream chain remain. The physical wet spring-transfer path and Reverb potentiometer are not production features. The fixed zero-wet equivalent must preserve the M-034 no-wet electrical boundary. M-034 already matched five connected AC boundaries to 0.0002204 dB maximum magnitude and 0.0000132° maximum phase difference, with 1 µV maximum DC difference. No M-034/reference measurement is repeated here.

The M-030 Normal load equivalent remains the target for the omitted Normal signal path: V1A/V1B DC currents 1.384643 mA / 1.324642 mA, AC plate-to-cathode resistances 56.958 kΩ / 58.194 kΩ, original interelectrode capacitances, and 47 nF / 220 kΩ MIX branch.

## C3 measured evidence

The four ngspice decks completed and produced logs. The analyzer stopped at the active-region gate because the physical NLOAD transistor is still near saturation.

| Measurement | C3 result | Existing reference / target | Review |
|---|---:|---:|---|
| Shared KA DC | 2.178987 V | 2.172600 V | +6.387 mV |
| NLOAD current | 1.319063 mA | 1.324780 mA | −0.432% |
| V2B1 current | 1.330890 mA | 1.324780 mA | +0.461% |
| NLOAD VCE | 0.101849 V | Must exceed 0.25 V screening floor | FAIL |
| Loaded gain, 1 kHz | 253.1976 V/V | 271.9 V/V | −6.878% |
| Zin, 1 kHz | 824.662 kΩ | 824.629 kΩ | +0.004% magnitude |
| Zin phase, 1 kHz | −33.654° | −32.94° | −0.714° |
| Zout, 100 Hz | 36.506 kΩ | 37.270 kΩ | −2.05% magnitude |
| Zout, 1 kHz | 36.506 kΩ | 36.622 kΩ | −0.32% magnitude |
| Zout phase, 1 kHz | −0.0753° | −3.54° | Not matched |
| Zout, 10 kHz | 36.500 kΩ | 28.967 kΩ | +26.0% magnitude |
| Zout phase, 10 kHz | −0.7534° | −18.05° | Not matched |
| KA load-cell differential Z, 1 kHz | 1.6806 kΩ | 58.194 kΩ M-030 V1B incremental rp | −97.112%; not matched |

The C3 pull-up resistor did not provide adequate collector headroom: PN1=3.605087 V and NLOAD emitter=3.503238 V. The NLOAD collector-emitter voltage is only 0.101849 V. A passing current value does not make this load cell acceptable when its incremental impedance and active-region margin are wrong.

The 1.6806 kΩ KA differential impedance is a major mismatch against the M-030 V1B incremental plate-to-cathode target. The current-source implementation and AC load must be decoupled so that the DC current path does not collapse the required small-signal resistance. Do not solve this by inserting a forced DC voltage source into the production topology; the KA bias source exists only in the isolated impedance fixture.

C3's gain is now below, rather than above, the target. The Zout magnitude is close only at 1 kHz; its phase and frequency dependence remain materially wrong. Do not retune gain alone while the load-cell operating point and impedance are invalid.

## CI / fixture defects corrected for the next diagnostic run

The Zout fixture successfully extracted impedance, but its final `print v(PV2) i(I_OUT_TEST)` command emitted an ngspice error because `i(I_OUT_TEST)` is not a valid current-vector request for this independent current source. The imposed AC current is already known (1 mA); the unnecessary current print is removed.

The evidence-upload step was skipped whenever analysis failed, so the transient waveforms and generated decks were not preserved for review. The workflow now uploads evidence with `if: always()`, warning rather than masking an earlier failure if no artifact files exist. This is a diagnostic/reproducibility correction, not a circuit correction.

## Next engineering gate

C4 must not be a blind resistor tweak. First redesign the M-030 V1B physical load equivalent so its independent requirements are met simultaneously:

1. DC current at PN2→KA: 1.324642 mA nominal, with the shared KA network retained.
2. Incremental plate-to-cathode resistance: 58.194 kΩ at the reference operating point.
3. Original interelectrode capacitances and original 47 nF / 220 kΩ MIX branch retained.
4. NPN/PNP devices remain safely in their active regions across tolerance corners.
5. The local equivalent must be checked in the M-030 connected boundary before it is reintroduced into the V2B cascade.

Only after that load cell passes should the V2B gain and frequency-dependent output impedance be tuned again. The existing factory reference and M-030/M-034 accepted results remain unchanged; no original tube-reference tests are repeated.

**No C3 PASS is claimed. No C3 resistor values are frozen for the production BOM.**
