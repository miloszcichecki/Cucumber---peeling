# MAINBOARD selector and audio distribution — R0.2
Date: 2026-12-08
Branch: cab-fender-twin-bassman
Status: user-approved architecture; first implementation candidate awaiting KiCad/Freerouting validation.

## Approved signal topology
The MAINBOARD uses one central TLE2071AIP input buffer and one 1P8T break-before-make selector on the outputs only.

1. J_INPUT feeds U6 through the existing 1 MΩ input arrangement. U6 remains a unity-gain follower.
2. U6 BUFFER_OUT is a common low-impedance fanout bus connected to both module input contacts on every card slot: J_SLOT1–J_SLOT4 pads 4 and 6.
3. Each card's Twin and Bassman circuits remain electrically independent. The same buffered input signal is applied to all eight logical module inputs (four Twin and four Bassman positions).
4. Each module has its own output net. The eight output nets return separately to MAINBOARD and to the eight throws of a single-pole, eight-throw (1P8T), break-before-make, non-shorting selector.
5. The selector common connects directly to J_OUTPUT. No shared post-selector buffer is added.
6. Each module retains its own validated 680 Ω output isolator on the cabinet card.

## 1P8T connector pin map
J_SEL is now a nine-contact panel-switch harness:
| J_SEL pad | Signal | Function |
|---:|---|---|
| 1 | S1_TWIN_OUT | Throw 1 — Slot 1 Twin |
| 2 | S1_BASSMAN_OUT | Throw 2 — Slot 1 Bassman |
| 3 | S2_TWIN_OUT | Throw 3 — Slot 2 Twin |
| 4 | S2_BASSMAN_OUT | Throw 4 — Slot 2 Bassman |
| 5 | S3_TWIN_OUT | Throw 5 — Slot 3 Twin |
| 6 | S3_BASSMAN_OUT | Throw 6 — Slot 3 Bassman |
| 7 | S4_TWIN_OUT | Throw 7 — Slot 4 Twin |
| 8 | S4_BASSMAN_OUT | Throw 8 — Slot 4 Bassman |
| 9 | OUTPUT | Common — panel output |

The exact switch/harness order code and physical lug numbering remain provisional. Verify the manufacturer's contact numbering and break-before-make behavior before wiring. Do not infer the physical lug sequence from the PCB connector numbering.

## Physical J_SEL wire-pad arrangement — R0.2 routing correction

The external 1P8T selector remains off-board. J_SEL is only a group of nine isolated THT wire-solder pads; no switch, plug-in header or mechanical control is mounted on MAINBOARD.

The previous single-row 1×9 pad footprint was replaced by a 2×4 throw-pad matrix plus the common pad. This is a physical routing change only; the electrical pad map above is unchanged:
- Lower row: pads 1, 3, 5, 7 — Twin outputs for slots 1–4, left to right.
- Upper row: pads 2, 4, 6, 8 — Bassman outputs for slots 1–4, left to right.
- Pad 9: CAB_SELECTED common, placed to the right of the four paired columns.

The row order follows the actual daughtercard output-pad geometry: Bassman output pads are the upper source row and Twin output pads are the lower source row. Keeping each slot's Twin/Bassman pair in corresponding rows and keeping slot columns in the same left-to-right order allows the eight F.Cu traces to fan out without crossed nets. All nine contacts remain THT solder pads for external switch wiring.

## Card-edge interface remains unchanged
Each 805 socket active face remains:
1. +12V
2. -12V
3. PWR_0V
4. TWIN_IN
5. TWIN_OUT
6. BASSMAN_IN
7. BASSMAN_OUT
8. AGND

The MAINBOARD netlist assigns both input contacts (4 and 6) on all four slots to BUFFER_OUT. Outputs (5 and 7) remain eight distinct nets. Power and reference contacts continue directly to the four card slots; no power or ground conductor passes through the audio selector. Opposite spring row remains NC.

## Input loading — first-pass calculation
The current R0.7 cabinet circuits begin with 47 nF series capacitors and 31.0 kΩ (Twin) / 33.2 kΩ (Bassman) shunt resistors. With four cards installed, four Twin and four Bassman input branches are in parallel at BUFFER_OUT. First-order impedance estimate, before parasitics and real op-amp input effects:

| Frequency | One populated card (Twin + Bassman) | Four populated cards (eight inputs) |
|---:|---:|---:|
| 20 Hz | 86.2 kΩ | 21.5 kΩ |
| 100 Hz | 23.3 kΩ | 5.83 kΩ |
| 500 Hz | 16.4 kΩ | 4.10 kΩ |
| 1 kHz | 16.1 kΩ | 4.03 kΩ |
| 10 kHz | 16.0 kΩ | 4.01 kΩ |
| 20 kHz | 16.0 kΩ | 4.01 kΩ |

At 1 kHz, a 1 Vrms buffer output would deliver approximately 0.25 mArms into the four-card estimate. The guitar input still sees the existing nominal 1 MΩ input resistance because U6 isolates it from the downstream fanout load.

This calculation is an analytical first-order estimate, not a TLE2071AIP stability, distortion, output-swing or transient validation. Those tests remain mandatory before hardware release. Do not add per-branch resistors or change R0.7 filter values without a separate approved analysis and regression.

## Design rules and release boundary
- AGND remains a common signal reference; it is not switched.
- +12V, -12V and PWR_0V continue directly through the card-edge connectors, never through J_SEL.
- All eight modules receive the buffered input simultaneously when installed and powered.
- Only one module output is connected to OUTPUT at a time.
- The 1P8T switch must be break-before-make/non-shorting so two module outputs cannot be momentarily paralleled.
- Preserve the validated R0.7 cabinet circuits, TLE2074AIN DIP14 allocations, THT components and 680 Ω output isolators.
- MAINBOARD remains F.Cu-only with no vias; any crossovers must be explicitly documented insulated THT jumpers.
- This document supersedes the earlier R0.1 two-pole input/output selector description. Historical 2P8T notes are retained only as history and must not be used to wire the new board.

## Validation still open
- Run updated manifest validator and inspect the regenerated MAINBOARD netlist/board.
- Verify the eight-input BUFFER_OUT fanout routes without shorts and with acceptable copper topology.
- Verify eight independent output nets to J_SEL.1–J_SEL.8 and J_SEL.9 common to OUTPUT.
- Run KiCad DRC and the F.Cu-only validator; inspect the same-run jumper schedule.
- Validate TLE2071AIP loaded stability/noise/headroom at the full four-card input load.
- Verify the selected 1P8T switch lug order and BBM specification.
- Recheck AGND/PWR_0V and connector mechanics before fabrication.
