# AB763 V2A discrete candidate C1 — results and disposition R0.1

**Date:** 2026-12-03  
**Workflow:** [47139839168 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47139839168)  
**Artifact:** [15743501653](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47139839168/artifacts/15743501653)  
**Disposition:** PHYSICAL CANDIDATE TESTED; REJECTED AS A DIRECT ONE-TO-ONE V2A REPLACEMENT

## 1. Exact physical candidate tested

- U1: TI OPA1655ID, official TI macromodel.
- Q1: Central Semiconductor 2N5088, TO-92, official Central model.
- Q1 bias: R_C=27 kΩ, R_E1=360 Ω, R_E2=1 kΩ, C_E=100 µF, R_BIAS_TOP=780 kΩ, R_BIAS_BOTTOM=56 kΩ.
- U1-to-Q1 coupling: 10 µF with 100 Ω physical series resistor.
- V2A input compensation: 78.7 pF C0G physical capacitor.
- Factory V2A-to-TMB coupling: 47 nF film capacitor.
- Original passive TMB/Volume topology and physical three-terminal CTS pot models retained; Treble/Bass/Mid/Volume at 50% travel; Bright switch closed; 1 MΩ V2B input load retained.
- ±15 V supply rails are external bench supplies. The signal-path circuit contains no dummy transistor, ideal amplifier, substitute load or fixed-resistor pot replacement.

The vendor model files were downloaded at CI runtime and are not committed or redistributed:
- Central 2N5088.LIB SHA-256: b1c2a377017142e78dc7d2c3318c888617c82341055f91227471782ec4e6a7c0
- TI OPA1655.LIB SHA-256: d173ffa5276403e18fcf791ddd310b4390158b7a5ca779be851741d8a4d463c9

## 2. DC operating point

| Node / quantity | C1 result |
|---|---:|
| Q1 base | 0.980731 V |
| Q1 emitter | 0.393718 V |
| Q1 collector | 7.195967 V |
| Emitter bypass node | 0.289499 V |

The actual Central model gives a stable, plausible operating point around 0.29 mA collector current. This is a simulation result at 27 °C using the official nominal model; production corners are not yet assessed.

## 3. Small-signal comparison at 1 kHz

| Parameter | Tube V2A reference | C1 candidate | Difference |
|---|---:|---:|---:|
| Loaded gain | 45.582 V/V | 46.376 V/V | +1.74% (+0.150 dB) |
| Gain phase | 177.284° | 177.780° | +0.496° |
| Input impedance magnitude | 1.970 MΩ | 1.975 MΩ | +0.24% |
| Input impedance phase | −87.288° | −90.000° | −2.712° |
| Unloaded output impedance magnitude | 26.450 kΩ | 26.605 kΩ | +0.59% |
| Output impedance phase | −4.297° | −0.031° | +4.266° |

The candidate reproduces the 1 kHz gain and impedance magnitudes closely. Output-impedance phase and input-impedance phase are not exact, but the principal rejection reason is large-signal behaviour.

## 4. Large-signal comparison

| Grid-boundary input | Tube reference output | C1 output | Tube THD | C1 THD |
|---:|---:|---:|---:|---:|
| 100 mVpk | 4.5527 Vpk | 4.5130 Vpk | 0.4251% | 4.4400% |
| 250 mVpk | 11.3611 Vpk | 7.3202 Vpk | 1.0683% | 26.8372% |

- At 100 mVpk, fundamental amplitude is close (−0.08 dB), but C1 THD is approximately 10.4 times the tube-reference value.
- At 250 mVpk, C1 is strongly compressed/clipped: output fundamental is about 3.8 dB below the tube reference and THD is approximately 25 times higher.
- The tube reference remains almost linear at 250 mVpk (−0.019 dB gain compression); C1 does not.

## 5. Decision

**C1 is not acceptable as a direct one-to-one V2A replacement.**

What worked:
- official, orderable physical active-device candidates were used;
- input impedance magnitude closely matches the tube reference;
- loaded 1 kHz gain closely matches;
- unloaded 1 kHz output impedance magnitude closely matches;
- the original physical TMB/Volume topology and 47 nF coupling were preserved.

What failed:
- distortion at 100 mVpk is an order of magnitude too high;
- 250 mVpk headroom is insufficient on the ±15 V rails;
- the output-impedance phase is more resistive than the tube reference.

Do not tune the production design around C1's current 360 Ω emitter resistor. The nominal result demonstrates that a simple high-gain 2N5088 common-emitter stage is too nonlinear at the required voltage swing.

## 6. Next candidate decision

The next useful experiment is a deliberately lower-gain, more heavily emitter-degenerated physical 2N5088 stage, retaining the same input buffer, input capacitance, output impedance and original passive TMB. This tests whether the first pre-TMB gain can be reduced to improve linearity and headroom, with the missing gain recovered in the following physical stage after the tone stack.

This is a gain-redistribution candidate, not an accepted change to the Fender reference. The next stage must be designed and measured as a physical circuit before the complete signal path can be judged. No ideal gain block or artificial load will be used to hide the gain deficit.
