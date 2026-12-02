# Full factory reference scope decision R0.1

**Decision:** The reference model is the complete original Fender Twin Reverb AB763, reconstructed as a one-to-one system before any block is removed or replaced.

Include both Normal and Vibrato channels, complete spring-reverb send/driver/transformer/tank/recovery/return network, complete tremolo/optical modulation, all shared triodes and loading paths, original power supply including bias and heaters, phase inverter, four 6L6GC output stage, output transformer, global negative feedback, and the complete factory speaker system/cabinet load.

The speaker system must be represented by a documented frequency-dependent load/model. A fixed 4-ohm resistor is retained only as a diagnostic baseline, not as the complete loudspeaker model.

The complete factory reference and later semiconductor product are separate scopes. The later product may omit Normal and/or spring reverb, and may implement tremolo in semiconductors, but those decisions happen only after the complete reference has been mapped, modelled and validated. Before removing any block, quantify its DC/AC loading, neighbouring operating-point effects, impedances, shared-node interactions and dynamic influence. Replace one block at a time and compare against the frozen complete reference.

Reverb spring physics may use a documented behavioural or measured transfer model if a sufficiently detailed physical tank model is unavailable; its electrical interface and loading must not be omitted or replaced by an arbitrary dummy load.

Every model assumption and test result must be labelled and supported by source provenance. Unexecuted simulations are NOT RUN, never PASS.

This decision supersedes the earlier Vibrato-only / Normal-excluded / reverb-excluded / tremolo-excluded project scope recorded in the initial project brief and decisions table.
