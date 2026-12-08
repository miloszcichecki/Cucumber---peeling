# OPA channel-count audit R0.1
Date: 2026-12-06
Branch: cab-fender-twin-bassman
Scope: first physical card only — Twin Reverb 2x12 + Bassman 4x10.
Source: CAB_FENDER_PEQ_PARALLEL_AC_TEST_R0.3.cir and CAB_FENDER_PEQ_PARALLEL_SYNTHESIS_R0.1.md.

## Counting rule
Each ideal E-source used as an op-amp stand-in in the current deck represents one amplifier channel. Unity buffers, inverters, MFB stages, summing amplifiers and Sallen-Key stages each count as one channel. This is a topology count, not a package count and not a final hardware BOM.

## CAB-F1 Twin Reverb — 10 channels
| Block | Deck element | Channels |
|---|---|---:|
| LF first buffer | E_TW_BUF | 1 |
| LF active HP2 | E_TW_OPAMP | 1 |
| Upper-band splitter buffer | E_TW_SPLIT | 1 |
| Unity inverter | E_TW_INV | 1 |
| Four parallel MFB corrections | E_T1, E_T2, E_T3, E_T4 | 4 |
| Signed summer | E_TW_SUM | 1 |
| Final Sallen-Key LP2 | E_TW_LP | 1 |
| **Twin total** | | **10** |

## CAB-F2 Bassman — 10 channels
| Block | Deck element | Channels |
|---|---|---:|
| LF active section 1 | E_B1_OPAMP | 1 |
| LF active section 2 | E_B2_OPAMP | 1 |
| LF output buffer | E_B_OUT | 1 |
| Unity inverter | E_B_INV | 1 |
| Four parallel MFB corrections | E_B1_BP, E_B2_BP, E_B3_BP, E_B4_BP | 4 |
| Signed summer | E_B_SUM | 1 |
| Final Sallen-Key LP2 | E_B_LP | 1 |
| **Bassman total** | | **10** |

## Card-level arithmetic
- Twin: 10 single amplifier channels.
- Bassman: 10 single amplifier channels.
- Current card total: **20 single amplifier channels**.
- OPA2134PA contains 2 channels per PDIP-8 package.
- Direct package arithmetic if every ideal stage is retained: **20 / 2 = 10 OPA2134PA packages**.
- This is for the current card only. The six other cabinet profiles (on three future cards) are explicitly excluded.

## Important caveat
This audit counts the existing ideal topology exactly. It does NOT prove that every channel is indispensable in the final circuit. The Twin splitter is explicitly added to isolate the four MFB branches and inverter from the existing LF output divider. Bassman already has a buffered LF output. Some stages might be removed or combined only after a new loaded-network analysis and complete re-fit. No channels may simply be deleted based on the number of cabinet profiles.

## Next engineering task
Compare practical DIP quad/dual op-amp options and their authentic vendor SPICE models. Then test whether any buffers or gain stages can be removed while preserving:
- both profiles electrically independent,
- LF-to-PEQ loading and transfer response,
- upper-band PEQ target,
- phase and stability,
- ±12 V common-mode and output headroom,
- tolerance-corner performance.

Do not create a selector or shared output buffers at this stage.
