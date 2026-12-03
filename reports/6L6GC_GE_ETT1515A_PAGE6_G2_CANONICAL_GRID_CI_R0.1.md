# GE ET-T1515A page-6 canonical G2 grid — CI result R0.1

Date: 2026-12-03
Branch: main
Model: `models/6l6gc.inc` unchanged
Test: `tests/AB763_6L6GC_RCA_ETT1515A_PAGE6_G2_R0.1.cir`
Validator: `scripts/validate_6l6gc_rca_page6_g2.py`

## Execution

GitHub Actions run: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47060484376
Run ID: 47060484376
Head commit tested: `85d8462db29ca7e931ef0452b28621c23f4c1cc4`
Runner: Ubuntu; ngspice 45.2

Result: **PASS — 48 operating points captured**.

The test evaluates six Va values (100, 200, 300, 400, 500, 600 V) for each of eight Ec2 settings (50, 100, 150, 200, 250, 300, 350, 400 V), with Ec1=0 V. The validator confirms that, at each fixed Ec2, the canonical model returns identical Ig2 for all six Va values.

This confirms the expected structural behavior of the present equation; it does not validate the equation against the physical tube. The GE page-6 graph has not yet been digitized, and the uploaded CI artifact contains the ngspice log, model prediction CSV, and disposition text only.

## Canonical model grid

| Ec2 (V) | Ig2 model (mA) |
|---:|---:|
| 50 | 1.090454 |
| 100 | 3.084268 |
| 150 | 5.666163 |
| 200 | 8.723628 |
| 250 | 12.191641 |
| 300 | 16.026329 |
| 350 | 20.195483 |
| 400 | 24.674147 |

Each value repeats at all six Va points. These are computed model predictions, not readings from the GE graph.

## Artifact

Artifact name: `ab763-6l6gc-rca-page6-g2-r0.1`
Artifact ID: 15697122104
SHA-256: `f67b41975a91f0baae19a73ab2b4bff9a87a1d08f6b622df5ed349722108d407`

## Disposition

- ngspice fixture execution: PASS.
- 48 model predictions: captured.
- Va independence of canonical Bg2 branch: confirmed by construction.
- Physical GE graph digitization and residual comparison: OPEN.
- Canonical model edits: NONE.
