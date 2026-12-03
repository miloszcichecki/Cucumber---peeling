# Binding project decisions

| ID | Decision | Status |
|---|---|---|
| D-001 | Reconstruct the complete original tube amplifier before substitutions. | Accepted |
| D-002 | Reconstruct and characterize both Normal and Vibrato channels in the factory reference. The later semiconductor target may retain only the agreed channel(s). | Accepted; supersedes prior Vibrato-only scope |
| D-003 | Include the complete original reverb circuit and spring tank interface in the factory reference. A later replacement may omit physical spring reverb, but must preserve or deliberately replace its electrical loading and shared-node effects. | Accepted; supersedes prior reverb exclusion |
| D-004 | Include the complete original tremolo/optical modulation circuit in the factory reference. Evaluate retaining a semiconductor equivalent in the later design. | Accepted; supersedes prior tremolo exclusion |
| D-005 | Include original supply, phase inverter, output stage, output transformer, speaker system/load and NFB. | Accepted |
| D-006 | Preserve topology and nominal values unless a source-backed correction is demonstrated. | Accepted |
| D-007 | Replace blocks only after the complete tube reference is validated; change one block at a time. | Accepted |
| D-008 | Use vintage-realistic component tolerances and min/typ/max ranges. | Accepted |
| D-009 | Do not require manufacturer-specific SPICE models for every passive component. | Accepted |
| D-010 | Treat transformer model limitations separately from real transformer suitability. | Accepted |
| D-011 | Keep reproducible checkpoints and restore notes. | Accepted |
| D-012 | The factory reference must represent the complete Twin Reverb as a system, from both input channels through all effects and common stages to the output transformer and actual speaker-system load. | Accepted |
| D-013 | Speaker load must not be represented solely by a fixed 4-ohm resistor for fidelity claims. Use a documented frequency-dependent electro-mechanical loudspeaker/cabinet model, with a resistive 4-ohm load retained only as a diagnostic baseline. | Accepted |
| D-014 | The reference model must include all shared loading paths, DC operating-point interactions, transformer interfaces, bias and heater supplies, feedback paths, switching/control states and external tank/speaker interfaces before any block is removed. | Accepted |
| D-015 | Distinguish the complete factory reference from later product scope. Reverb spring physics need not be recreated in the eventual semiconductor product, but its original electrical effects must first be characterized in the reference. | Accepted |

| D-016 | The tube-free semiconductor product shall first use one common symmetric analog supply pair (+V / 0 V / −V) for the complete signal path. Nominal voltage remains open and must be selected by comparative full-connected validation; local conversion is allowed only after common-rail options demonstrably fail a defined requirement. | Accepted; see `AB763_SEMICONDUCTOR_POWER_ARCHITECTURE_DECISION_R0.1.md` |
| D-017 | The final semiconductor product shall not reproduce factory HT voltages or physically connect low-voltage devices to original tube plate nodes. The original tube amplifier remains the reference model only; high-voltage cascode studies are archived research, not the product architecture. | Accepted; supersedes the HV-cascode product path |
| D-018 | Investigate a cascaded physical transistor implementation for V2B to recover the gain intentionally removed by V2A C2, using the accepted factory two-port and connected dry/reverb boundary. | Accepted for investigation; no candidate PASS yet |

## Change control

Any proposed change to an accepted decision must include: the reason, source/evidence, affected files/tests, expected impact and explicit approval before it becomes binding.

## Reference-model rule

The complete factory AB763 is the sole comparison baseline. A reduced model, a partial preamp, a dry-only path, a simplified speaker resistor, or an unvalidated legacy deck must never be labelled the complete Twin Reverb reference.
