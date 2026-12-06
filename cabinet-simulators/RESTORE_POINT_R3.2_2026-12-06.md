# RESTORE POINT R3.2 — both complete PEQ networks pass generic finite-GBW sensitivity test

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous checkpoint: RESTORE_POINT_R3.1_2026-12-06.md
Validated run: 47710740749 — SUCCESS
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47710740749
Commit containing the corrected finite-GBW deck: 970ee22b7fa65022e70c60716bf0811ded6ad012

## New files
- `OPAMP_GENERIC_10MHZ_R0.1.lib`: generic finite-GBW model for sensitivity only.
- `CAB_FENDER_PEQ_FINITE_GBW_TEST_R0.1.cir`: both complete Twin/Bassman networks with 20 finite-GBW amplifier instances.
- `validate_finite_gbw_r01.py`: comparison of 28 checkpoints per network.
- `FINITE_GBW_NETWORK_CROSS_CHECK_R0.1.md`: full method, results and limitations.

## Confirmed numeric result
ngspice 45.2; generic model A0=100 dB, GBW≈10 MHz, Rout=25Ω, rail clamps ±12V.
- Twin max absolute deviation vs ideal R0.3: 0.0101 dB.
- Bassman max absolute deviation vs ideal R0.3: 0.0246 dB.
- Overall max: 0.0246 dB, acceptance limit 0.75 dB.
- All 28 checkpoints for each cabinet passed.
This confirms only the generic linear finite-GBW sensitivity gate, not TLE2074-specific performance.

## Correction captured
The first test version incorrectly treated two unity-gain VCVS buffer stages as open-loop amplifiers, causing saturation and a failed run. The deck was corrected so both are closed-loop followers. The failed run is not hidden; corrected run 47710740749 is SUCCESS.

## Preserved baseline
- Ideal VCVS PEQ deck R0.3 unchanged.
- Twin C12N open/semi-open 2×12 and Bassman P10R 4×10 remain independent.
- 20 active channels remain the current topology.
- ±12V rails; THT passives preferred; no buffer/selector redesign or extra cabinet families.
- No mic modelling.
- No final hardware/BOM claim.

## Remaining gates before complete cabinets
1. Passive tolerance/corner sweep and gain matching of both complete networks.
2. Resolve TI TLE2074 model coefficient discrepancy against official SLOJ114 or an independently validated model.
3. Device-level noise, THD, slew, swing/current, overload recovery, capacitive-load stability and rail interaction.
4. Verify package-level crosstalk and 5-vs-6 quad package allocation.
5. Freeze schematic, exact BOM/prices, PCB and mechanical interface only after circuit gates pass.

Status: full-network generic finite-GBW linear sensitivity PASS; actual TLE2074 and physical cabinet modules remain unfinished.
