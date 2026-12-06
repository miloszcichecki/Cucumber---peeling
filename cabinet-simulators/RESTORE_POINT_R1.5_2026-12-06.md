# CAB FENDER — restore point R1.5 — 2026-12-06

**Branch:** `cab-fender-twin-bassman`  
**Parent:** R1.4 (`21b9c56a453fe6fc0c3650cf87268bad54c59ddb`)  
**Decision:** one passive, mechanically ganged 2P8T rotary selector switches both input and output for the same selected cabinet module.

## 1. User-confirmed selector concept

The user prefers an ordinary mechanical rotary selector rather than an electronic matrix or unnecessary relay/control complexity.

Use one mechanically ganged two-pole, eight-position selector (2P8T), preferably break-before-make:
- Pole 1: common input (after common protection and optional neutral buffer) to the selected cabinet module input.
- Pole 2: selected cabinet module output to the common line output feeding the separate microphone-simulator board.
- Both poles use the same shaft and position, so input and output always correspond to the same module.

## 2. Position map

| Selector position | Card | Module | Cabinet |
|---:|---|---|---|
| 1 | Card 1 | A | Fender Twin Reverb 2×12 |
| 2 | Card 1 | B | Tweed Bassman 4×10 |
| 3 | Card 2 | A | Future cabinet 3 |
| 4 | Card 2 | B | Future cabinet 4 |
| 5 | Card 3 | A | Future cabinet 5 |
| 6 | Card 3 | B | Future cabinet 6 |
| 7 | Card 4 | A | Future cabinet 7 |
| 8 | Card 4 | B | Future cabinet 8 |

## 3. Signal flow

`Input → common protection / optional unity buffer → 2P8T mechanical selector`

Pole 1 routes the input to one module. That selected module's independent cabinet-only filter chain processes the signal. Pole 2 routes only that same module's output to the common output connector and separate microphone-simulator board.

Unselected modules are disconnected from both the input feed and common output. No cabinet outputs are summed. Microphone modelling remains entirely downstream and on a separate board.

## 4. Electrical checks before part selection

- Confirm availability of a genuine 2P8T mechanical rotary switch with suitable audio-contact quality and break-before-make action.
- Verify contact resistance, insulation/isolation, mechanical life, terminal layout and wiring practicality.
- Calculate input loading and source impedance with all selector positions.
- Verify output contact resistance against the output/load impedance and required bandwidth.
- Measure switching pops/clicks and off-position isolation. Add mute/discharge only if necessary.
- Keep pole-1 and pole-2 wiring paired, labelled and physically separated where useful to avoid capacitive coupling.
- A common input buffer is optional, not assumed mandatory. It must be neutral, wideband, low-noise and adequately headroomed.
- Do not introduce electronic switches or relays unless measurements establish a real need.

## 5. Preserved card and project architecture

- One card contains two independent cabinet-only filter modules.
- Four cards provide eight possible cabinet modules.
- Shared system power/backplane is permitted; every cabinet filter, gain/feedback network and compensation network remains module-specific.
- Initial card: Twin Reverb 2×12 with two Jensen C12N, and Tweed Bassman 5F6-A 4×10 with four Jensen P10R.
- Future cards are not in the current engineering scope; no extra cabinet family work until the first Twin/Bassman card is complete.
- Separate common microphone-simulator board remains downstream.
- Preferred THT passives; SOIC op amps only on preassembled THT adapters.

## 6. Engineering status

This is an architecture decision, not a component selection or a completed circuit. The exact rotary switch part, buffer requirement, signal-level contracts, filter circuits, power budget, crosstalk, noise, tolerance validation, PCB and BOM remain open. No fabrication-readiness claim is made.

## 7. Next work

1. Preserve the mechanical 2P8T topology in the system interface.
2. Establish realistic source, module-input, module-output and downstream-load impedances and levels.
3. Calculate contact-resistance effects and parasitic capacitance/crosstalk for a practical front-panel wiring harness.
4. Decide whether a common input buffer is needed based on loading and signal integrity.
5. Continue Twin and Bassman circuit validation without expanding into future cabinet families.
