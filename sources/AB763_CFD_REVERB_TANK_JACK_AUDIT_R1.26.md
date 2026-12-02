# AB763 reverb tank and external jack interface audit — R1.26

**Date:** 2026-12-02  
**Branch:** `main`  
**Factory authority:** C-FD AB763 schematic and matching C-FD layout  
**Independent source checks:** Hoffman AB763 schematic notes; Accutronics tank specification references; Bench Swell AB763 circuit model.

## 1. Factory interface inventory

The C-FD schematic/layout show these off-board signal interfaces:
- Normal channel HIGH/LOW input jacks;
- Vibrato channel HIGH/LOW input jacks;
- reverb input and reverb output tank jacks;
- reverb footswitch jack;
- vibrato/tremolo footswitch jack;
- speaker jack;
- external-speaker jack.

The layout image visibly labels the rear-panel group as VIBRATO PEDAL, REVERB PEDAL, REVERB OUTPUT and REVERB INPUT. The two speaker jacks are separately shown at the output end. These interfaces are part of the complete factory circuit and must be represented with their normalled contacts, not replaced with ideal sources or permanently connected test loads.

## 2. Reverb tank identification

The C-FD factory schematic depicts an external reverb unit and its input/output connections but does not print a tank manufacturer/model number. An independent AB763 schematic transcription identifies the Accutronics **4AB3C1B** as the associated Twin Reverb tank. Current replacement references for this tank identify:
- nominal input impedance: 8 Ω;
- nominal output impedance: 2.25 kΩ;
- long decay;
- insulated input connector and grounded output connector.

This is a strong standard-configuration candidate, not a model number printed on the C-FD factory sheet. Preserve it as the reference tank configuration while retaining the possibility of production/service replacement variants.

The tank must not be represented as a resistor pair alone. Its input coil, mechanical spring transfer/decay, output coil, grounding and cable loading all affect the signal. A suitable implementation can combine:
- input-coil resistance and inductance;
- measured or documented tank electromechanical transfer/impulse response;
- output-coil resistance and inductance;
- output cable and recovery-stage loading.

## 3. Reverb driver transformer TR4

The factory transformer list identifies TR4 as **125A20B** (export-model parts box qualification applies to the printed list). The independent modern replacement cross-reference associates 125A20B with Hammond 1750A, but that is not an original factory winding specification.

A separate AB763 modelling reference uses an illustrative TR4 model around 22.5 kΩ:8 Ω, with primary inductance/leakage assumptions. Those values are useful as candidate model bounds only; they are not promoted to factory measurements or a validated 125A20B model.

Required before final transient/tank validation:
- original or measured TR4 primary and secondary DCR;
- turns ratio;
- magnetising inductance;
- leakage inductance;
- winding capacitance;
- core-loss/saturation behaviour;
- winding polarity;
- tank input impedance curve and impulse response for the selected 4AB3C1B reference tank.

## 4. Jack and footswitch behaviour — endpoint closure still required

The factory drawing confirms the jack functions, but the complete pin-contact truth table has not yet been transcribed. Keep the following explicit:
- Reverb INPUT jack tip/sleeve and any normalled contact;
- Reverb OUTPUT jack tip/sleeve and any normalled contact;
- tank cable shield/ground relationship at both ends;
- Reverb footswitch jack contacts and whether the switch grounds or opens the reverb return/mix path;
- Vibrato pedal jack contacts and whether the footswitch grounds or opens the oscillator control node;
- both input-jack HIGH/LOW normalled switching networks per channel;
- speaker and EXT SPKR jack normalled contacts.

Do not assume the footswitch is a generic SPST-to-ground or that all jack sleeves share an ideal ground node without tracing the actual C-FD symbols and layout grounding.

## 5. Reverb signal path cross-check

The independent schematic transcription supports this functional path:
1. Vibrato-channel second-stage output splits at the factory dry node.
2. A 500 pF branch feeds the V3 12AT7 reverb-driver input.
3. V3 triode sections are paralleled and drive TR4 primary.
4. TR4 secondary drives the external tank input.
5. Tank output returns to the V4A recovery grid through the reverb-output connection.
6. V4A plate signal passes through the 0.003 µF coupling capacitor to the Reverb control.
7. Reverb wiper is coupled through the 470 kΩ return/mix path to V4B.
8. V4B combines the wet return with the dry feed and drives the common channel mixer/tremolo path.

The detailed factory component endpoints remain governed by the existing R1.19 trace; this document adds the tank/interface model boundary and does not replace that signal-path ledger.

## 6. Closure ledger

| Item | Result | Status |
|---|---|---|
| Reverb input/output jacks | Factory layout labels both | FACTORY SOURCE-TRACE |
| Reverb pedal jack | Factory layout labels it | FACTORY SOURCE-TRACE |
| Vibrato pedal jack | Factory layout labels it | FACTORY SOURCE-TRACE |
| Standard Twin tank candidate | Accutronics 4AB3C1B | CROSS-SOURCE CANDIDATE |
| Tank nominal input/output impedances | 8 Ω / 2.25 kΩ | SECONDARY SPECIFICATION |
| Factory tank part number | Not printed on C-FD sheet | OPEN / CONFIGURATION |
| TR4 identity | 125A20B | FACTORY SOURCE-TRACE |
| Original TR4 winding model | Not supplied by factory drawing | OPEN |
| Tank impulse/transfer response | Not supplied by factory drawing | OPEN MODEL DATA |
| Reverb/pedal jack contact truth tables | Not yet fully traced | OPEN |
| Complete tank+TR4 dynamic model | Not implemented | NOT BUILT |

## 7. Acceptance state

- Factory jack inventory: **SOURCE-TRACE PASS**.
- 4AB3C1B reference tank: **CROSS-SOURCE CANDIDATE**, not a C-FD printed part number.
- Tank 8 Ω input / 2.25 kΩ output: **SECONDARY SPECIFICATION**.
- TR4 factory identity 125A20B: **SOURCE-TRACE PASS**.
- TR4 winding parameters and polarity: **OPEN**.
- Jack and footswitch normalled-contact truth tables: **OPEN**.
- Complete reverb tank/transformer transient model: **NOT BUILT**.
- Complete connected factory netlist: **NOT ASSEMBLED**.
- Full-reference SPICE validation: **NOT RUN**.
