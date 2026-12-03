# AB763 TMB / Volume physical potentiometer candidates — R0.1

**Date:** 2026-12-03  
**Status:** ORDER-CODE CANDIDATES; NOT PURCHASE OR MECHANICAL FREEZE  
**Reference:** User-authorized read-only cross-check of the user's secondary Fender Twin Reverb simulator repository, miloszcichecki/Fender-Twin-Reverb-simulator-, document docs/engineering/RACK15_TMB_POTENTIOMETER_PART_CANDIDATE_SCREEN_2026-12-01.md.

## 1. Physical component candidates

| Control | Manufacturer / series | Order-code candidate | Nominal | Taper |
|---|---|---|---:|---|
| Treble | CTS 450G | 450GT25K254A2S | 250 kΩ | 10% Audio / Curve A |
| Bass | CTS 450G | 450GT25K254A2S | 250 kΩ | 10% Audio / Curve A |
| Middle | CTS 295 | 295T220K103A21 | 10 kΩ | 10% Audio, code 2 |
| Volume | CTS 450G | 450GT25K105A2S | 1 MΩ | 10% Audio / Curve A |

These are concrete physical order-code candidates, not abstract “A-taper” placeholders. The cited secondary-repository screen records the manufacturer code decoding and datasheet cross-check. The current repository must still retain the manufacturer datasheets/checksums and independently verify orderability before BOM freeze.

## 2. Mechanical candidate details

- CTS 450G and 295 are 24 mm panel-mount rotary potentiometer families.
- 3/8-32 bushing thread and 0.625 in metal shaft / split-knurled option.
- Solder-lug terminals; CTS 295T has a rear-formed lug configuration that differs from the 450G.
- Confirm rack-panel thickness, shaft projection, knob fit, terminal clearance, rear-body clearance and supplier availability before freezing the mechanical design.

## 3. Electrical model used in R0.8

The R0.8 reference decks use explicit three-terminal POT3 subcircuits for the four tone/volume controls. Each model contains:
- the complete resistive track split at the moving tap;
- a position parameter representing mechanical shaft travel;
- an audio-taper power-law approximation passing through 10% of total resistance at 50% shaft travel;
- a finite 0.1 Ω nominal wiper-contact resistance;
- an optional total-track tolerance parameter.

The track segments inside this subcircuit are the physical resistive element of the potentiometer. They are not separate fixed resistors substituted for the control. Every control retains all three terminals and a movable wiper.

The current reference setting is 50% shaft travel for all four controls:
- Treble 250 kΩ-A: 225 kΩ upper segment / 25 kΩ lower segment;
- Bass 250 kΩ-A rheostat: 25 kΩ active wiper-to-end resistance;
- Middle 10 kΩ-A rheostat: 1 kΩ active wiper-to-end resistance;
- Volume 1 MΩ-A: 900 kΩ upper segment / 100 kΩ lower segment.

The CTS 295 detailed taper curve must not be assumed identical to CTS 450G solely because both carry a 10% Audio designation. Before final knob-position response is frozen, obtain the CTS 295 curve or measure a sample and update the POT3 shape parameter/curve accordingly.

## 4. Acceptance before BOM / PCB freeze

1. Obtain the exact manufacturer datasheets and preserve revision plus SHA-256 checksum in the current repository.
2. Confirm current orderability and supplier availability for all three order codes.
3. Confirm the CTS 295 measured/datasheet taper curve.
4. Verify physical dimensions and shaft/knob fit in the actual 2U rack panel.
5. Measure sample total resistance and wiper resistance at representative shaft positions if exact response matters.
6. Re-run the loaded tone-stack response using the actual selected pot curves and the real downstream load.
7. Keep these controls as physical pots in the BOM, netlist and schematic. Do not freeze any resistor-pair replacement into the production circuit.

**No potentiometer MPN is yet a final purchasing/BOM freeze.**
