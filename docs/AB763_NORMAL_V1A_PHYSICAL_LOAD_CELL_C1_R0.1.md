# Physical Normal V1A load-equivalent cell C1 — design basis R0.1

**Date:** 2026-12-03  
**Branch:** `main`  
**Status:** FIRST PHYSICAL CANDIDATE — official-model validation pending

## Reference target

Accepted M-030 Normal V1A reference:
- DC collector current PN1 → KN1: 1.38464302 mA.
- Incremental plate-to-cathode resistance: 56.9580357 kΩ.
- Original physical KN1 cathode network: 1.5 kΩ / 25 µF.
- Original Normal output coupling and MIX branch remain 47 nF / 220 kΩ in the eventual connected integration.

Original M-030 reference data are already accepted. Do not repeat the tube-reference measurement campaign.

## First physical candidate

- Q_LOAD: Central Semiconductor 2N5088, official vendor model.
- R_BIAS_TOP: 252 kΩ from +15 V to base-bias node QB.
- R_BIAS_BOTTOM: 100 kΩ from QB to ground.
- R_BASE_SER: 10 kΩ from QB to transistor base.
- C_BIAS_BYP: 10 µF from QB to ground.
- R_E: 1.0 kΩ from emitter to KN1.
- C_RP_AC: 100 µF physical capacitor in series with R_RP.
- R_RP: 58.4 kΩ from the coupling-capacitor node to KN1.
- Original physical KN1 network: 1.5 kΩ / 25 µF.

The initial values are derived from the accepted V1B cell and the M-030 V1A operating point. R_RP compensates for the finite output conductance of the real transistor so the complete differential PN1-to-KN1 port, rather than the shunt resistor alone, matches the reference.

## Measurement fixture only

- L_PLATE_FEED = 100 kH supplies DC to PN1 and presents high AC impedance, placing the 2N5088 in forward-active operation for this isolated test.
- R_C_SENSE = 1 Ω measures collector current from its voltage drop.
- I_TEST injects 1 A AC directly between KN1 and PN1.
- These fixture elements are not production PCB components. No ideal current source, controlled source or dummy device is part of the production load cell.

## Quantitative acceptance limits

The workflow will enforce:
- Collector current error <= 1.0% versus 1.38464302 mA.
- Differential |Z| error <= 0.5% versus 56.9580357 kΩ at 100 Hz, 1 kHz and 10 kHz.
- Absolute phase <= 0.1° at those points.
- VCE >= 2.0 V.

## Next decision

Run the official Central 2N5088 model and inspect the actual artifact. If the first candidate misses the target, adjust only the physical bias/shunt values or bias-node AC stiffness, retaining the original KN1 1.5 kΩ / 25 µF network. Do not mark PASS from workflow execution success alone.

After V1A passes independently, integrate the V1A and accepted V1B physical load cells with the original 47 nF / 220 kΩ Normal MIX branch and retained Vibrato shared-node network. Validate the connected MIX response against M-030/M-034 before proceeding to V2B.
