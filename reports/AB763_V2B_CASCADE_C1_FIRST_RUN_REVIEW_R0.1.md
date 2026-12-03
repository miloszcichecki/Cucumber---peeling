# AB763 V2B cascade C1 — first official-model run review R0.1

**Run:** [47161024065 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47161024065)  
**Artifact:** [15753476349](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47161024065/artifacts/15753476349)  
**Simulator:** ngspice 45.2  
**Disposition:** EXECUTION PASS; CIRCUIT NOT ACCEPTED

## Reused factory targets

No tube-reference measurements were repeated. The candidate was compared against the already accepted C2 V2A/TMB drive and V2B output targets:
- 100 mVpk guitar-equivalent input: 3.8882 mVpk at GV2; target PV2 = 1.05772 Vpk.
- 250 mVpk guitar-equivalent input: 9.6977 mVpk at GV2; target PV2 = 2.63916 Vpk.
- Loaded gain target at 1 kHz: 271.9 V/V.
- Zin at 1 kHz: 824.629 kΩ / −32.94°.
- Zout at 1 kHz: 36.622 kΩ / −3.54°.

The reference sources remain the existing V2B two-port report and V2A discrete C2 results.

## C1 results

| Measurement | C1 result | Existing target | Review |
|---|---:|---:|---|
| Loaded gain, 1 kHz | 493.558 V/V | 271.9 V/V | +81.5%, too high |
| Gain phase, 1 kHz | +179.416° | Inverting | Polarity is correct |
| Zin magnitude, 1 kHz | 824.662 kΩ | 824.629 kΩ | +0.004%, close |
| Zin phase, 1 kHz | −33.654° | −32.94° | −0.714° difference |
| Zout magnitude, 1 kHz | 0 Ω reported | 36.622 kΩ | INVALID FIXTURE; do not use |

| Transient case | PV2 fundamental | Factory target | H2–H10 THD |
|---|---:|---:|---:|
| 100 mVpk guitar-equivalent | 1.91887 Vpk | 1.05772 Vpk | 0.04377% |
| 250 mVpk guitar-equivalent | 4.78342 Vpk | 2.63916 Vpk | 0.11977% |

The gain overshoot is consistent across both transient levels (about 1.81×). Distortion is low in this local fixture, but the output amplitude is not matched.

## Measurement-fixture defect

The first Zout generator replaced the factory C_VIB_DRY line with a test source, then deleted the entire downstream-output text block containing that source. The resulting deck had no active PV2 test source, so its reported 0 Ω was not a circuit result. The subsequent C2 generator correction addresses the ordering: remove the downstream block first, then insert a 1 V AC reverse-drive source at PV2 and calculate Zout from the inverse voltage-source current. The analyzer now rejects missing or near-zero Zout.

## Remaining integration boundary

C1 is a local screening fixture, not a fully connected V2A C2/TMB-to-output implementation. It also does not yet reproduce the complete accepted M-030 Normal V1B load-only network: the final physical implementation still needs the DC current path, the 58.194 kΩ incremental plate-to-cathode conductance, original interelectrode capacitances, and the 47 nF / 220 kΩ MIX branch load. The complete M-034 dry/reverb downstream boundary must be restored at integration. These are known integration requirements, not reasons to repeat the original reference campaign.

## Next action

C2 retains the topology but reduces V2B2 collector resistance from 18 kΩ to 10 kΩ as a first-order gain correction. Review the corrected Zout fixture, DC operating point/current balance, gain, phase, Zin, output amplitude and THD. Then implement the complete M-030 physical load network and integrate the accepted V2A C2/TMB and M-034 downstream boundary before any system-level acceptance.

**No C1 or C2 circuit PASS is claimed by this report.**
