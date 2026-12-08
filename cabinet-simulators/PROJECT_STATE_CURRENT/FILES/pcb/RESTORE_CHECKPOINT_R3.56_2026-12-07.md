# RESTORE CHECKPOINT R3.56 — 2026-12-07

## Branch state
Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Placement generator correction commit before this checkpoint: `f6b07fdc6700ce9c21120179bc78449aa90157e9`

## CAB-FENDER placement work
- Replaced global MaxRects packing with five independent functional zones assigned from the authoritative `SourceRef` fields in `CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv`.
- Functional flow:
  1. Twin LF/input/HP2/split/inverter + local power entry/star link
  2. Twin MFB T1–T4
  3. Twin summer/final LP + Bassman LF/HP2
  4. Bassman LF output/inverter + B1/B2
  5. Bassman B3/B4 + summer/final LP/output
- Corrected the zone map CSV to use the real manifest SourceRef values for all 112 entries.
- Expanded the provisional candidate envelope from 120 × 58 mm to 160 × 78 mm to allow functional grouping and THT service spacing. This is a candidate envelope, not mechanically frozen.
- Added explicit SourceRef mapping for `R_TW_OUT` and `R_BASS_LF_LOAD`.
- Generator report tuple and board-size report were corrected.
- Static mapping audit: 112/112 entries assigned; counts: zone 1=19, zone 2=27, zone 3=23, zone 4=18, zone 5=24, temporary J1=1.

### CI history
- Run 105 (`173f826f`) failed because `R_TW_OUT` had no zone mapping.
- Run 106 (`e31dfdb8`) confirmed same missing mapping before correction.
- Run 107 (`f73d56e2`) reached report generation but failed because report loop unpacked 6 tuple values while placement now emitted 7.
- Both issues have been corrected.
- Run 108 (`f6b07fdc`, ID 47840356638) was still in progress at checkpoint time, on the KiCad install step. It includes corrected report tuple and board envelope. Do not mark the zoned generator as passing until a later workflow run completes successfully.
- The previous placement CI baseline (run 104) passed manifest and MAINBOARD validators, single-sided checks and KiCad diagnostic, but used the old un-zoned placement.

## MAINBOARD
- Preserve the existing component placement exactly; user explicitly said not to spend time rearranging it.
- Continue with route planning under the F.Cu-only constraint.
- HONGQIWEI 805 16P socket geometry and pad numbering are not physically verified. Connector-facing copper remains blocked pending physical sample measurement.
- Preserve selector isolation: BUFFER_OUT → Pole 1 common → selected slot input; selected slot output → corresponding Pole 2 throw; Pole 2 common → OUTPUT. Never fan BUFFER_OUT to all slot inputs.

## SM57 simulation result
Workflow run 46: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47838291223
Status: **SUCCESS**.
- ngspice 47 XSPICE build succeeded.
- Analytical source/load regression passed.
- Approximate on-axis transfer-fit regression passed.
- E96 component synthesis, matched-difference summer and 0.1%/1% MFB corner arithmetic passed.
- Physical TLE2074AIN and OPA1656 macro-model cascades both ran.
- A/B equivalence passed: max measured AC delta was 0.0137 dB (at 15 kHz), well inside 0.15 dB limit; transient extrema differed by about 2.1%, inside 5% limit.
- TLE2074AIN measured gain: 20 Hz −16.7683 dB; 100 Hz −4.7115 dB; 1 kHz −0.1647 dB; 5.36 kHz +6.0565 dB; 10.513 kHz +3.3416 dB; 15 kHz −3.3943 dB; 18 kHz −5.3926 dB.
- These results establish close equivalence of the two op-amp models, not final target-response, noise, overload/headroom, or stability sign-off.
- Prefer TLE2074AIN for the current design because it is a genuine PDIP-14 device usable in ordinary THT sockets. OPA1656 adds SOIC-8/adapter procurement and mechanical uncertainty without measurable response advantage in this A/B.
- Keep the ordinary THT socket requirement. Do not freeze SM57 until noise integration, clipping/headroom and stability/ringing are tested.

## Manufacturing constraints
- Single-sided only: copper on F.Cu; no B.Cu tracks/zones; no vias.
- Any crossover must be an explicit insulated THT wire jumper with documented net, endpoints and wire length.
- Prefer THT components; no SMD soldering by the user.
- Do not claim any board is routed or fabrication-ready while electrical pads remain unconnected.
