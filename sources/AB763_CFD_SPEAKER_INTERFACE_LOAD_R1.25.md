# AB763 speaker interface and factory cabinet-load closure — R1.25

**Date:** 2026-12-02  
**Branch:** `main`  
**Factory sources:** C-FD AB763 schematic and matching C-FD chassis layout  
- Schematic: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763.pdf
- Layout: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf
**Secondary references:**  
- Fender output-transformer chart: https://www.bustedgear.com/images/resources/Fender%20Output%20Transformer%20Chart.pdf
- Hammond Twin Reverb transformer cross-reference: https://www.hammfg.com/electronics/transformers/guitar/twin-reverb
- Gridleak AB763 Twin Reverb version guide: https://gridleak.app/versions/fender-twin-reverb/

## 1. Factory output interface

The C-FD schematic shows:
- TR3 output transformer, identified in the factory transformer box as 125A29A;
- a nominal 4 Ω speaker-output interface;
- internal speaker connection and a separate external-speaker jack;
- two 12-inch speaker symbols in the cabinet/load representation.

The matching C-FD layout independently shows the chassis speaker jack and EXT SPKR jack. This confirms that the external speaker connection is part of the factory interface and cannot be omitted from the terminal ledger.

The Fender output-transformer cross-reference lists Twin Reverb / 125A29A at 4 Ω nominal. Hammond's current replacement cross-reference also identifies 125A29A as the Twin Reverb output-transformer reference and offers a 4 Ω replacement. These secondary sources corroborate the nominal output impedance, but Hammond's replacement transformer is **not** the original factory winding model.

## 2. Cabinet load model boundary

The canonical amplifier reference must include the factory two-speaker cabinet load as a frequency-dependent load, not a 4 Ω resistor.

The C-FD drawing establishes a two-speaker interface but does not identify the fitted speaker manufacturer/model or provide impedance-vs-frequency curves. Period Twin Reverb examples are reported with different speaker families: Jensen C12N and Oxford 12T6 as common configurations, with JBL D120F as a factory option. Therefore no single driver model is claimed as universal for every AB763 C-FD production unit.

Engineering representation:
- model two individual 12-inch drivers;
- use a documented impedance-vs-frequency model for each driver, including resonance peak and inductive rise;
- connect them in the factory cabinet topology;
- retain nominal combined load of 4 Ω as the reference check;
- retain the EXT SPKR jack and its switching/parallel behaviour in the interface model;
- keep driver make/model as a selectable production configuration until the target cabinet's original speaker labels/part numbers are established.

For a nominal 4 Ω pair of identical drivers in parallel, each individual driver is nominally 8 Ω. This is a load-model inference from the combined 4 Ω interface, not a factory speaker part-number claim.

## 3. Speaker jack and external-jack endpoint closure

The schematic/layout establish the presence and function of SPKR and EXT SPKR. The exact switched-contact truth table, jack normalled-contact endpoints, sleeve grounding and behaviour with:
- no external plug;
- internal speaker connection only;
- external speaker inserted;
- both internal and external speakers connected

must be traced from the jack symbols and layout contacts before freezing the complete SPICE interface. Do not model the external jack as a permanently parallel third speaker without checking its normalled contact arrangement.

The TR3 secondary hot → speaker output hot/tip and secondary common → return/chassis remain the working cross-source candidate. The NFB 820 Ω source is tied to the speaker-output hot candidate. The transformer winding dot/polarity remains OPEN.

## 4. Transformer-model boundary

Factory identity remains TR3 125A29A, with 4 Ω nominal output. Available replacement specifications are useful only as a bounded proxy if original winding measurements cannot be obtained. Do not import a replacement's 2 kΩ primary, DCR, leakage inductance, magnetising inductance, interwinding capacitance or bandwidth as if those were measured factory 125A29A parameters.

Required original-OT model data:
- primary-to-secondary turns ratio / reflected load;
- primary half-winding DCR and balance;
- secondary DCR;
- magnetising inductance;
- leakage inductance;
- interwinding capacitance;
- core loss and saturation behaviour;
- winding polarity/dot convention.

Until sourced or measured, parameterize these as explicit ranges and mark the original transformer model as provisional. The full amplifier may not pass output-power or NFB-stability acceptance based on a replacement-transformer proxy alone.

## 5. Updated load closure ledger

| Item | Result | Status |
|---|---|---|
| Factory TR3 identity | 125A29A in C-FD transformer list | FACTORY SOURCE-TRACE |
| Nominal speaker output | 4 Ω | FACTORY / SECONDARY CORROBORATION |
| Two-speaker cabinet interface | Two speaker symbols in factory schematic | FACTORY SOURCE-TRACE |
| Internal and EXT SPKR jacks | Both shown in layout and schematic | FACTORY SOURCE-TRACE |
| Individual driver impedance | Nominal 8 Ω each if equal parallel pair | INFERRED FROM 4 Ω TOTAL; confirm driver configuration |
| Original speaker manufacturer/model | Not identified on C-FD drawing | OPEN / PRODUCTION VARIANT |
| Driver impedance curves | Not supplied by factory schematic/layout | OPEN MODEL DATA |
| EXT SPKR normalled-contact truth table | Not yet terminal-traced | OPEN |
| TR3 winding data and polarity | Not available from factory drawing | OPEN |
| Frequency-dependent two-driver cabinet model | Not yet implemented | NOT BUILT |

## 6. Acceptance state

- Factory speaker interface and two-driver load representation: **SOURCE-TRACE PASS**.
- Nominal 4 Ω output: **CORROBORATED**.
- Individual speaker identity and impedance curves: **OPEN**.
- Speaker/EXT SPKR jack switched-contact map: **OPEN**.
- Original TR3 electrical model and absolute winding polarity: **OPEN**.
- Complete frequency-dependent cabinet load: **NOT BUILT**.
- Complete connected factory netlist: **NOT ASSEMBLED**.
- Full-reference SPICE validation: **NOT RUN**.
