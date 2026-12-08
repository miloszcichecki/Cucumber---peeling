# CAB-FENDER — 2×8 card interface and grounding correction R0.1

Date: 2026-12-07  
Branch: `cab-fender-twin-bassman`  
Status: **architecture correction; pin count fixed, AGND implementation and connector geometry not yet frozen.**  
Authority: this note supersedes earlier 12-contact / duplicated-rail contact budgets in the pre-PCB documents.

## 1. Physical interface

- The card interface is physically **2×8 contacts**.
- For the single-sided copper card, only one 8-contact row is used; the other 8-contact row is physically present but left entirely NC/unconnected.
- The active row carries eight functions. It is not a 12-contact or 16-contact electrical interface.
- Do not duplicate +12 V, −12 V or power 0 V across contacts unless a later current/contact-rating calculation explicitly requires a revision.
- Preserve the user's separate audio-ground conductor between Main Board 1 and Main Board 2. Do not silently merge it into the power-return conductor in the harness.

## 2. Active-row signal budget

| Active-row function | Count | Working net name |
|---|---:|---|
| Positive supply | 1 | +12V |
| Negative supply | 1 | -12V |
| Supply midpoint / power return | 1 | PWR_0V |
| Twin input | 1 | TWIN_IN |
| Twin output, after its 680 Ω isolator | 1 | TWIN_OUT |
| Bassman input | 1 | BASSMAN_IN |
| Bassman output, after its 680 Ω isolator | 1 | BASSMAN_OUT |
| Separate audio reference/return conductor | 1 | AGND |
| **Total active contacts** | **8** | |

The order above is a functional proposal, not a released pin-number assignment. Pin numbering must follow the exact connector drawing and the physical orientation/keying.

## 3. Grounding rules

- PWR_0V and AGND are distinct conductors across the inter-board harness.
- AGND is not a second arbitrary ground plane and must not be tied to PWR_0V at multiple points.
- The exact single-point relationship between PWR_0V and AGND must be defined from the complete system grounding topology, including the PSU star, Main Board 1, Main Board 2, input/output jack sleeves, cable shields and chassis bonding.
- The local op-amp supply midpoint and the signal reference must not be allowed to acquire an uncontrolled DC offset. The design review must therefore check where the single-point bond belongs and calculate/measure the voltage difference under worst-case rail current.
- Local 100 nF and 10 µF supply decoupling returns must be assigned deliberately. Do not route high-frequency supply bypass current through a narrow audio-reference trace.
- Until this analysis is complete, AGND remains a dedicated interface net with a documented single-point bond **TBD**. Do not short AGND to PWR_0V by default in the PCB layout.

## 4. Connector and PCB implications

- The connector must expose a physical 2×8 arrangement, or a mechanically equivalent arrangement with one active 8-contact row and one unused 8-contact row.
- The selected connector must be compatible with the user's vertical card insertion and horizontal backplane arrangement, the 1.6 mm nominal card thickness (still subject to the actual connector), and THT/home-assembly constraints.
- Exact connector part number, contact plating, footprint, pin numbering, insertion depth and retention geometry remain OPEN. The earlier CONNFLY 1×16 and EDAC 12-contact proposals are not approved substitutes for the specified 2×8 physical arrangement without a documented mechanical equivalence check.
- The card outline and edge/contact artwork must not be frozen until the actual connector drawing is selected and checked.
- The single-sided PCB must continue to use wire links where required; no plated vias or hidden second copper layer.

## 5. Superseded statements

The following earlier assumptions are withdrawn for this interface:
- 12 required electrical contacts per dual-simulation card;
- duplicated +12 V, −12 V and PWR_0V contacts;
- separate Twin and Bassman analogue-return contacts as two additional connector pins;
- any 12/14/16-contact connector shortlist treated as the already-agreed physical interface.

The validated R0.7 Twin and Bassman filter networks, component values, op-amp allocation and simulation evidence are unchanged. This interface correction does not authorize changes to those circuits.

## 6. Required engineering checks before pinout/PCB freeze

1. Reconstruct the complete ground connections between Main Board 1 and Main Board 2 and identify the existing separate audio-ground cable endpoints.
2. Trace PSU PWR_0V, AGND, input/output jack sleeves, chassis bond and shield connections; identify every possible ground loop.
3. Choose exactly one intentional AGND↔PWR_0V bond point and confirm the supply midpoint/reference relationship is acceptable there.
4. Calculate worst-case voltage drop on PWR_0V and AGND conductors and check op-amp input/output common-mode margins.
5. Check contact current ratings for +12 V, −12 V and PWR_0V; AGND must not be assumed to share power-return current.
6. Confirm the selected physical 2×8 connector's mating geometry and contact numbering against the actual board/backplane arrangement.
7. Only then assign physical pin numbers, footprints, PCB tracks and production artwork.

**Release status:** not fabrication-ready. No routed PCB, ERC, DRC, toner-transfer artwork or physical connector coupon is claimed by this document.
