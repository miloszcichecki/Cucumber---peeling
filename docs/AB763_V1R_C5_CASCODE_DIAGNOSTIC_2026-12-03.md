# AB763 V1R C5 cascode diagnostic checkpoint — 2026-12-03

## Repository
- Branch: `main`
- Current diagnostic code commit: `741445834f3d904b46b86371ce088218e1f9c116`
- C3 canonical deck remains unchanged: `tests/AB763_V2B_CASCADE_C3_2N5088.cir`
- C4 failure evidence remains preserved in artifact `15761390830`.

## Verified C4 evidence
Artifact `ab763-v1r-c4-selected-nominal-evidence` was downloaded and inspected directly.
At 27 °C, one representative low-corner case:
- KA = 2.172600 V
- PN1 = 3.158048 V
- Q_NLOAD current = 1.334602 mA
- Q_PLOAD current = 1.325401 mA
- Q_NLOAD VCE = 0.164696 V
- Q_PLOAD VEC = 8.032404 V
- ZKA at 1 kHz = 5.7135 kΩ

This confirms the NPN sink is close to saturation and the measured port impedance is far below the 58.194 kΩ reference. Current mismatch is only about 9.2 µA in this particular case, so matching DC currents alone cannot repair the output impedance.

## C5 candidate
New isolated experiment added:
- `scripts/generate_v1r_c5_cascode_nominal.py`
- `.github/workflows/ab763-v1r-c5-cascode-nominal.yml`
- C5 uses an NPN common-base cascode above the existing NPN sink.
- Cascode base divider: 100 kΩ / 49.9 kΩ from +15 V to ground.
- PNP emitter-resistor nominal trim sweep: 2.860 kΩ, 2.865 kΩ, 2.870 kΩ, 2.875 kΩ, 2.880 kΩ.
- The generator starts from C3 but writes separate candidate decks; it does not overwrite C3.
- Uses the same KA test bias and 1 kHz ZKA measurement method as C4.

## CI history
- Run `47177531326` failed before simulation because the first version of the C5 model-name regex was over-escaped.
- Regex corrected in commit `741445834f3d904b46b86371ce088218e1f9c116`.
- Run `47177604697` completed, but its first C5 deck omitted the C4 bias-helper transistors and did not reproduce the C4 fixture; its numerical results are invalid for topology comparison and must not be used.
- The generator was corrected to reproduce all C4 bias-helper elements and nominal resistor values before inserting the cascode.
- Corrected-fixture run: `47177952230`, commit `9a8f0d09adbfe597ba3468e25758dadabb7e4062`; queued/in progress at checkpoint update.
- Do not interpret the C5 candidate as PASS until the corrected run has completed and its logs are inspected.

## Next steps
1. Retrieve run `47177952230` and inspect the five nominal trim logs; disregard the earlier C5 logs because their fixture differed from C4.
2. Select no trim value unless PN1, Q_NLOAD VCE, Q_NCAS VCE, PNP compliance, current balance and ZKA are all physically acceptable.
3. If one nominal trim is promising, run only targeted 0 °C / 50 °C cases at that trim and adjacent resistor values.
4. If the cascode does not achieve the reference impedance, investigate a PNP-side compliance/cascode issue or the 61.7 kΩ shunt/reference definition before adding more circuitry.
5. Keep C3 and C4 evidence immutable; C5 remains an experimental branch of the design, not the new canonical solution.

## Status
C4 = FAIL. C5 = DIAGNOSTIC PENDING. No PASS claimed.
