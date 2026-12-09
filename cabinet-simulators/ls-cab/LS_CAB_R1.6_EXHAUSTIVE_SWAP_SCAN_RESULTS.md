# LS-Cab R1.6 — exhaustive targeted component-swap scan

**Run:** GitHub Actions #48211578445 (success)  
**Commit tested:** `f1ff2f5000b0d354c11579b5e1d4ce0ab5e6686c`  
**Date:** 2026-12-09  
**Reference deck:** `LS_CAB_TL072_R1.6.cir`  
**Engine:** ngspice 45.2, TI SLOJ067 TL072 macro-model  
**Scope:** values of existing components only; no topology, footprint, PCB, or layout changes.

## Result in one sentence

For matching the digitized white Mesa curve, the previously identified three-part change **C7 = 1.5 nF, R15 = 39 kΩ, R8 = 1.8 kΩ remains the best result** among the 1,079 tested combinations. None of the previously proposed extra swaps improves its Mesa high-band score while retaining the low-band guard.

## What was scanned

The fixed core set, tested both absent and present:
- C7: 4.7 nF -> 1.5 nF
- R15: 10 kΩ -> 39 kΩ
- R8: 6.8 kΩ -> 1.8 kΩ

Additional proposed swaps:
- C8: 1.2 nF or 1.5 nF
- C29: 100 pF, 120 pF, 150 pF, or 220 pF
- C5: 560 pF or 680 pF
- C16: 560 pF or 680 pF
- R14: 4.7 kΩ
- C9: 120 pF

The script evaluated all subsets of the optional component list and the listed value choices, with and without the core set: **1,079 ngspice runs**. Every case is a value substitution at an existing reference designator.

## Mesa-target ranking

Metric: RMS error relative to the digitized Mesa white graph, after 1 kHz normalization. Lower is better. The low-band guard requires 50 Hz–5 kHz error no more than 0.5 dB above the original baseline.

| Candidate | Mesa 50 Hz–5 kHz | Mesa 5–20 kHz |
|---|---:|---:|
| Original R1.6 | 3.860 dB | 19.292 dB |
| **C7 1.5 nF + R15 39 kΩ + R8 1.8 kΩ** | **3.015 dB** | **6.422 dB** |
| C16 560 pF + C29 220 pF + C8 1.5 nF + R14 4.7 kΩ | 3.316 dB | 6.753 dB |
| C16 680 pF + C29 220 pF + C8 1.5 nF + R14 4.7 kΩ | 3.311 dB | 6.776 dB |
| C16 680 pF + C29 220 pF + C8 1.2 nF + R14 4.7 kΩ | 3.288 dB | 6.779 dB |
| C16 560 pF + C29 220 pF + C8 1.2 nF + R14 4.7 kΩ | 3.293 dB | 6.797 dB |

The best candidate without the three-part core is the four-swap combination in row 3; it is still worse than the three-part core on Mesa high-band RMS (6.753 vs 6.422 dB). Adding further swaps to the core also worsened the Mesa high-band score in the tested grid.

## Green LS-Cab graph ranking — a different objective

If the target is the author's green LS-Cab curve rather than the Mesa white curve, a different candidate wins:
- C7 1.5 nF, R15 39 kΩ, R8 1.8 kΩ, plus C29 220 pF.
- Green 5–20 kHz RMS: 0.624 dB.
- Mesa 5–20 kHz RMS: 8.456 dB.

This is **not** recommended for the Mesa-target build: it improves fit to the green LS-Cab graph while making the Mesa comparison worse. This confirms that the two graph targets are not interchangeable.

## Decision for a Mesa-oriented build

**Provisional Mesa MOD: change only three existing parts:**
1. C7: 4.7 nF -> 1.5 nF
2. R15: 10 kΩ -> 39 kΩ
3. R8: 6.8 kΩ -> 1.8 kΩ

Do not add C8, C29, C5, C16, R14, or C9 changes to the Mesa-target BOM on the basis of this scan. They did not beat the core three-part result.

## Important limits — not yet a purchase-ready validated mod

- The exhaustive modified-combination scan used the **9 V** R1.6 deck only. The workflow separately ran the original 9 V and 12 V decks, but it did not yet rerun every modified combination at 12 V.
- No Monte Carlo tolerance analysis of the selected modified three-part combination has been completed.
- No transient/headroom/clipping or stability check of the modified build has been completed.
- The target is a 15-point digitization of the white curve in the LS-Cab build document, described as Mesa 4x12 V30. Exact Mesa cabinet revision, speaker production revision, microphone, axis, distance, room, and measurement chain are undocumented.
- Consequently this is an electrical simulation fit to a published graph, not proof of acoustic identity or listening equivalence to a physical Mesa cabinet.
- The original R1.6 netlist/BOM remains unchanged. This report does not authorize changing the PCB or its layout.

## Reproducibility

Full Actions run and artifacts:
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/48211578445

Exhaustive CSV outputs are attached to that workflow artifact:
- `LS_CAB_R1.6_EXHAUSTIVE_MESA_ALL.csv`
- `LS_CAB_R1.6_EXHAUSTIVE_MESA_SHORTLIST.csv`
- `LS_CAB_R1.6_EXHAUSTIVE_GREEN_ALL.csv`
- `LS_CAB_R1.6_EXHAUSTIVE_GREEN_SHORTLIST.csv`

The branch keeps the original PCB/layout unchanged and stores this scan as an experimental result only.
