# AB763 V1R C4 failure diagnosis — 2026-12-03

## Repository state
- Repository: `miloszcichecki/Cucumber---peeling`
- Branch: `main`
- HEAD inspected: `a1f1466fa4f31b41e269449729a67a9166265613`
- Latest commit: `Fix V1R CI shell escaping`
- Workflow run: `47175852527`
- Job: `144501352922`
- Preserved artifact: `ab763-v1r-c4-selected-nominal-evidence` (artifact ID `15761390830`)

## What is actually complete
- V1R selected-nominal corner generator creates 192 decks (3 temperatures × 64 independent resistor corners).
- All 192 ngspice 45.2 batch simulations execute.
- Analyzer parses the logs and writes CSV/JSON evidence.
- Artifact upload succeeds.
- The shell escaping corrections are effective; the run failure is NOT a shell/parser/installation failure.

## Measured result — FAIL
- 0 °C: 0/64 pass
- 27 °C: 0/64 pass
- 50 °C: 2/64 pass
- Total: 2/192 pass
- Current error range: −2.236% to +2.431%
- NPN VCE range: 0.136–7.987 V
- PNP VEC range: 0.300–8.085 V
- 1 kHz ZKA error range: −94.690% to +1.844%

Strict limits currently encoded in analyzer:
- |current error| ≤ 1%
- |current-balance error| ≤ 1%
- NPN VCE ≥ 0.5 V
- PNP VEC ≥ 1.0 V
- |ZKA error| ≤ 1%

## Engineering interpretation
The run is a genuine electrical failure. The near-zero NPN VCE and PNP VEC values indicate that one or both active devices enter saturation in many corners. The severe negative ZKA error is consistent with loss of small-signal output resistance when the source/sink pair loses compliance. The independent high-side PNP source and low-side NPN sink are biased separately; their current mismatch moves the high-impedance PN1 node toward a rail. The 1.3 MΩ pull-up is too weak to restore a stable operating point.

This is the leading diagnosis, not yet a proven single-component root cause. Do not mark V1R C4 PASS and do not loosen the limits to make CI green.

## Next work — avoid another blind 192-case sweep
1. Preserve the canonical C3 deck and the failed V1R evidence unchanged.
2. Use a single nominal DC/AC diagnostic deck first. Report PN1, both transistor currents, NPN VCE, PNP VEC, and ZKA at 1 kHz.
3. Compare a current-balanced/feedback-regulated source-sink variant against the present independently biased pair. The design objective is to hold the required current and port impedance while retaining adequate VCE/VEC compliance across 0/27/50 °C.
4. Only after a nominal variant meets the electrical targets, run a small targeted corner set (temperature extremes and worst resistor directions); expand to the full 192 only if the targeted set passes.
5. Keep all alternatives in separate candidate decks. Do not overwrite `tests/AB763_V2B_CASCADE_C3_2N5088.cir` or change the canonical topology without measured evidence.

## Status
V1R C4 = FAIL / diagnosis checkpoint saved. Next task is a controlled comparison of a feedback/current-balanced topology, not more shell fixes and not a blind tolerance sweep.
