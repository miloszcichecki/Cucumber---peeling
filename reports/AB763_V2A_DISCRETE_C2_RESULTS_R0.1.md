# AB763 V2A gain-redistribution candidate C2 — corrected interface results R0.1

**Date:** 2026-12-03  
**Workflow:** [47140842245 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47140842245)  
**Artifact:** [15745171487](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47140842245/artifacts/15745171487)  
**Disposition:** PROMISING PRE-TMB GAIN-REDISTRIBUTION BLOCK; FOLLOWING V2B PHYSICAL STAGE REQUIRED

## 1. Physical circuit tested

C2 uses the same official TI OPA1655ID and Central 2N5088 models as C1, but increases unbypassed emitter degeneration:
- R_C=27 kΩ;
- R_E1=2.0 kΩ unbypassed;
- R_E2=1.0 kΩ DC bias resistor, bypassed by C_E=100 µF;
- R_BIAS_TOP=560 kΩ, R_BIAS_BOTTOM=56 kΩ;
- OPA1655 unity buffer, 100 Ω output series resistor and 10 µF coupling capacitor;
- 78.7 pF physical input-capacitance compensation;
- factory 47 nF V2A-to-TMB coupling;
- original physical TMB/Volume pots and Bright network retained.

The TMB output load now includes both the physical 1 MΩ V2B grid-return resistor and a physical 105 pF C0G input-capacitance component. The original V2B two-port impedance is not purely resistive; this capacitor reproduces its dominant 1 kHz input-capacitance behaviour. It is part of the physical next-stage interface, not a dummy load.

Vendor model hashes (downloaded at CI runtime, not stored in the repository):
- Central 2N5088.LIB: b1c2a377017142e78dc7d2c3318c888617c82341055f91227471782ec4e6a7c0
- TI OPA1655.LIB: d173ffa5276403e18fcf791ddd310b4390158b7a5ca779be851741d8a4d463c9

## 2. C2 operating point

| Node / quantity | Result |
|---|---:|
| Q1 base | 1.343242 V |
| Q1 emitter | 0.759840 V |
| Q1 collector | 8.172258 V |

The operating point is centred with useful collector headroom on the ±15 V platform.

## 3. C2 small-signal interface at 1 kHz

| Parameter | C2 result |
|---|---:|
| Loaded gain, V2A grid to collector | 10.0074 V/V (20.006 dB) |
| Gain phase | 177.620° |
| Input impedance | 1.9746 MΩ, −90.000° |
| Unloaded output impedance | 26.913 kΩ, −0.024° |

The input and output impedance magnitudes remain close to the corrected V2A reference (1.970 MΩ and 26.450 kΩ respectively). The deliberate difference is the approximately 13.2 dB lower gain.

## 4. Large-signal behaviour

| Grid-boundary input | C2 collector fundamental | C2 THD, H2–H10 | Tube V2A output | Tube V2A THD |
|---:|---:|---:|---:|---:|
| 100 mVpk | 1.00032 Vpk | 0.2237% | 4.55273 Vpk | 0.4251% |
| 250 mVpk | 2.49495 Vpk | 0.6166% | 11.36108 Vpk | 1.0683% |

C2 remains linear at both tested levels:
- gain is 10.003 V/V at 100 mV and 9.980 V/V at 250 mV;
- no severe compression or clipping is present;
- distortion is lower than the tube V2A reference, unlike C1.

C2 is not intended to match the tube V2A local voltage gain. The reduction is deliberate to retain headroom and reduce transistor nonlinearity.

## 5. Corrected passive TMB transfer and required next-stage gain

The transient data include the actual TMB input and Volume-wiper voltages. With the 105 pF V2B input-capacitance component fitted:

| Input | Tube V2B grid (from reference M-036) | C2 Volume wiper | Required ratio |
|---:|---:|---:|---:|
| 100 mVpk | 17.6778 mVpk | 3.8882 mVpk | 4.547× |
| 250 mVpk | 44.1151 mVpk | 9.6977 mVpk | 4.549× |

The passive TMB/Volume transfer from V2A output to the V2B grid is therefore preserved to approximately 0.2% at 1 kHz. The difference is the intentionally lower C2 pre-TMB gain.

The original V2B two-port reference is already measured and must be reused:
- H at 1 kHz: 59.810 V/V, phase +178.37°;
- Zin at 1 kHz: 824.629 kΩ, phase −32.94°;
- Zout at 1 kHz: 36.622 kΩ, phase −3.54°.

To recover the original V2B plate signal after C2, the following physical stage needs approximately **271.9 V/V loaded gain at 1 kHz** (4.548 × the original V2B gain). The 1 MΩ + 105 pF input interface is already represented in C2. The following stage must reproduce the V2B output impedance and drive the factory 20 nF C_VIB_DRY coupling into the complete connected Vibrato dry/reverb network.

## 6. Decision

C2 is a viable pre-TMB gain-redistribution candidate:
- it retains the physical Fender tone-stack topology and controls;
- it preserves the TMB/Volume transfer with the corrected V2B input load;
- it has input/output impedance magnitudes close to the tube V2A reference;
- it is substantially more linear and has more headroom than C1 at 100 mV and 250 mV.

It is **not** a complete V2A one-to-one replacement. The 13.2 dB gain reduction must be recovered by the following physical V2B replacement. The next design task is therefore a real V2B gain stage with approximately 271.9 V/V loaded gain, 824.6 kΩ // 105 pF input, approximately 36.6 kΩ output impedance, and the factory 20 nF C_VIB_DRY / complete downstream dry-reverb interface.

No ideal gain block, dummy load, fixed-pot substitute or non-PCB helper element is authorized in that next stage.


**Boundary clarification (2026-12-03):** the V2B tube reference is not a phase-inverter input stage. Its plate drives the factory 20 nF C_VIB_DRY capacitor and the connected Vibrato dry/reverb network. The measured V2B H(f) includes that downstream network; the V2B Zout fixture disconnects only C_VIB_DRY/downstream loading. Any next-stage design must use that boundary. The 100 nF / 220 kΩ PI load mentioned in the initial draft was an incorrect carry-over from a different circuit and is withdrawn.


## 7. Scope qualification — local port result, not full-connected PASS

The C2 deck is a physical local V2A/TMB candidate test with a 1 MΩ resistor and 105 pF C0G component representing the measured V2B input load at 1 kHz. It does not yet include the complete physical downstream dry/reverb loading or the physical Normal V1B shared-node load. The 1 kHz TMB transfer comparison is therefore a local port-boundary result, not a full-connected system PASS.

The 105 pF component is a real intended PCB part; it is not an ideal/dummy element. Before accepting C2 in the full amplifier, integrate it with the physically implemented V2B stage and physical equivalents for omitted Normal/reverb loading. Preserve the factory 20 nF C_VIB_DRY interface and the shared KA network. The current report's gain, distortion and impedance results remain valid for the stated local test fixture only.
