# Physical Normal V1B load-equivalent cell C1 — execution status R0.3

**Date:** 2026-12-03  
**Branch:** `main`  
**Current disposition:** ACTIVE-REGION BIAS TEST PASSED; BIAS/CURRENT AND HIGH-FREQUENCY MATCH STILL OPEN

## Reference target

Accepted M-030 reference-only load target:
- DC collector current PN2 → KA: 1.324642 mA.
- Incremental plate-to-cathode resistance at 1 kHz: 58.194 kΩ.
- Shared KA network: physical 820 Ω / 25 µF.
- Original reference equivalent retains tube-model interelectrode capacitances. Its behavioural current source and AC shunt are reference-analysis devices, not production components.

## Physical candidate

- Central Semiconductor 2N5088 with official vendor model.
- 247 kΩ / 100 kΩ base divider, 10 kΩ base series resistor, 1 kΩ emitter resistor.
- Physical 100 µF capacitor in series with 62 kΩ PN2-to-KA AC shunt.
- Physical shared KA network: 820 Ω / 25 µF.
- The 10 kΩ series base resistor and 62 kΩ shunt remain the candidate values at this checkpoint.
- Test-only elements: I_KA_BIAS, differential I_TEST, 1 Ω collector sense resistor, and high-impedance plate-bias feed. They are not production PCB components.

## Measurement-fixture corrections and evidence

Run [47144728925](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47144728925) completed, but its artifact used ground-referenced AC injection and calculated emitter current instead of collector current. It is not valid acceptance evidence.

The corrected deck at commit `9082bbf7865d587641db2ef6401157e3f9886df9`:
- Injects 1 A AC directly between KA and PN2.
- Measures `V(PN2,KA)`.
- Measures collector current through a 1 Ω fixture sense resistor.
- Reports emitter current separately and prints VCE.

Run [47147983919](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47147983919) succeeded with the corrected differential measurement. Results:
- Collector current: 1.325031 mA (+0.0293% vs 1.324642 mA).
- Emitter current: 1.327402 mA.
- VCE: 0.1913 V.
- |Z|: 56.604 kΩ at 100 Hz; 56.522 kΩ at 1 kHz; 49.959 kΩ at 10 kHz.
- Phase: −0.0045° at 100 Hz; −0.0519° at 1 kHz; −0.4768° at 10 kHz.

This run confirmed the low impedance was real for the measured topology, and exposed inadequate collector-emitter headroom (near saturation). Do not accept this operating point.

## Active-region bias experiment

Commit `9733120e7a3cb724d056f35716ba5997ae007e59` replaced the 10 MΩ plate-feed/current-source fixture with a 100 kH DC feed inductor. This is a measurement fixture only: it biases the collector at the +15 V rail while presenting high AC impedance.

Run [47148217512](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47148217512) completed successfully:
- V(PN2) = 15.000 V; V(Q_E) = 3.5311 V; VCE = 11.4689 V.
- Collector current = 1.341287 mA (+1.256% vs target).
- Emitter current = 1.343332 mA.
- |Z| = 56.604 kΩ at 100 Hz; 56.522 kΩ at 1 kHz; 49.958 kΩ at 10 kHz.
- Phase = −0.0045° at 100 Hz; −0.0519° at 1 kHz; −0.4768° at 10 kHz.

The high-headroom experiment confirms the transistor can present approximately 56.5 kΩ at 1 kHz, but the collector current is 1.26% high and the 10 kHz impedance is about 14.2% below the 58.194 kΩ reference. **This is not a PASS.**

## Current next experiment

Commit `3bfc8b437b6e8dc8bd3d92b4af38891902917ca1` adds a physical 10 µF bypass capacitor from the base-divider node QB to ground. The intent is to reduce AC movement of the bias node and improve the current sink's output-impedance flatness. This is a test candidate only; the Actions run is pending at this checkpoint.

Inspect the resulting artifact for:
- collector current against 1.324642 mA;
- differential |Z| and phase at 100 Hz, 1 kHz and 10 kHz;
- VCE/headroom;
- whether the added capacitor improves high-frequency impedance without destabilizing the DC operating point.

Do not tune the shunt value or create another V1B topology until this result is assessed. Do not proceed to V1A before V1B is accepted.

## Historical artifact disposition

Runs 47143207993 / 47143217080 are stale for the corrected AC-only shunt topology: their artifact includes 0.1959 mA DC through the old DC-connected 62 kΩ shunt. Run 47144728925 has the wrong AC measurement reference and current metric. Runs 47147983919 and 47148217512 are valid diagnostic evidence but fail at least one electrical target.
