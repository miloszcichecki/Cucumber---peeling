# AB763 V1R C5 cascode diagnostic checkpoint — 2026-12-03

## Repository
- Branch: `main`
- C5 corrected-fixture run commit: `9a8f0d09adbfe597ba3468e25758dadabb7e4062`
- C5 result documentation commit follows this checkpoint.
- C3 canonical deck remains unchanged: `tests/AB763_V2B_CASCADE_C3_2N5088.cir`
- C4 failure evidence remains preserved in artifact `15761390830`.
- C5 corrected evidence is preserved in artifact `15761692223`.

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
- C5 uses an NPN common-base cascode above the existing NPN sink.
- Cascode base divider: 100 kΩ / 49.9 kΩ from +15 V to ground.
- PNP emitter-resistor nominal trim sweep: 2.860 kΩ, 2.865 kΩ, 2.870 kΩ, 2.875 kΩ, 2.880 kΩ.
- The generator starts from C3 but writes separate candidate decks; it does not overwrite C3.
- Uses the same KA test bias and 1 kHz ZKA measurement method as C4.
- The corrected generator reproduces the C4 bias-helper devices and nominal fixture values before inserting the cascode.

## Corrected C5 CI run and measured results
- Corrected workflow run: `47177952230`, status completed / success.
- Job: `nominal-cascode`; all seven steps completed successfully.
- Evidence artifact: `15761692223`.
- The earlier run `47177604697` is invalid for topology comparison because its deck omitted the C4 bias-helper transistors. Do not use its numerical results.

All five corrected-fixture nominal cases completed at 27 °C:

| R_PLOAD_E | Q_NLOAD VCE | Q_NCAS VCE | Q_PLOAD VEC | ZKA @ 1 kHz |
|---:|---:|---:|---:|---:|
| 2.860 kΩ | 1.2996 V | 6.5757 V | 0.3384 V | 4.020 kΩ |
| 2.865 kΩ | 1.2996 V | 6.5661 V | 0.3419 V | 4.230 kΩ |
| 2.870 kΩ | 1.2996 V | 6.5559 V | 0.3461 V | 4.509 kΩ |
| 2.875 kΩ | 1.2995 V | 6.5449 V | 0.3511 V | 4.905 kΩ |
| 2.880 kΩ | 1.2995 V | 6.5327 V | 0.3574 V | 5.503 kΩ |

- Q_NLOAD current: approximately 1.32717 mA.
- Q_PLOAD current: approximately 1.32185–1.32188 mA.
- Q_NCAS current: approximately 1.32505 mA.
- The PNP/NPN source-sink mismatch is approximately 5.3 µA (about 0.4%); gross DC current imbalance is not the cause.
- ZKA is only 4.02–5.50 kΩ, i.e. 6.9–9.5% of the 58.194 kΩ reference (error −93.1% to −90.5%). The small 100 Hz–10 kHz variation confirms this is not a narrow single-frequency issue.
- The NPN sink now has about 1.30 V VCE and the cascode device about 6.53–6.58 V VCE, so the original NPN saturation problem is materially relieved.
- However, Q_PLOAD has only about 0.34–0.36 V VEC. Its high-side compliance is now the leading suspect for the remaining low port impedance. This is a diagnosis to test, not yet a proven root cause.

## Decision
- C4 = FAIL.
- C5 = FAIL against the 58.194 kΩ impedance target. CI success means the simulations ran, not that the circuit passed.
- Do not select any of the five R_PLOAD_E values as a solution.
- Do not relax the acceptance criteria.
- C3 and C4 evidence remain immutable; C5 remains an experimental candidate, not the canonical solution.

## Next steps
1. Keep the existing NPN cascode and its 100 kΩ / 49.9 kΩ bias unchanged for the first isolation experiment.
2. Run a small, targeted PNP-side compliance diagnostic: vary the PNP bias network (not another broad R_PLOAD_E sweep), record PNP VEC, PNP current, PN1, both NPN VCE values, current balance and complex ZKA at 100 Hz / 1 kHz / 10 kHz.
3. Include a same-fixture baseline point and reject any point that only raises ZKA by moving the KA operating point or materially unbalancing source/sink current.
4. If increased PNP compliance does not restore ZKA, isolate the 61.7 kΩ AC shunt/reference definition and measure the PNP source output impedance separately before changing topology.
5. Run 0 °C / 50 °C corners only after a physically acceptable nominal point exists.
