# Validation protocol

No result is a PASS until the exact deck, simulator/version, model set, conditions and relevant output are retained.

## 0. Reconstruction integrity

- Trace every component and connection to an identified schematic/source.
- Verify tube pin numbering, device models, supply rails, grounds and transformer winding polarity.
- Check coupling/bypass capacitor polarity where applicable.
- Record assumptions and unresolved ambiguities before simulation.
- The canonical reference is the complete, factory-connected AB763 system defined in the current project scope. Do not silently downgrade it to a dry-path, channel-only, preamp-only, PI-only or output-stage-only model.

## 0A. Whole-reference-first rule — mandatory

- The first electrical validation target is the complete connected factory reference: both channels, all shared triodes/nodes, reverb send/driver/transformer/tank interface/recovery/return/mix, optical tremolo and its LDR loading, original PSU and bias/heater networks, PI, all four 6L6GC tubes, factory OT, global NFB and the frequency-dependent two-speaker load.
- Do not disconnect, bypass, delete, mute by arbitrary dummy termination, or replace any factory block to make the first full-reference simulation converge or to obtain a cleaner measurement.
- A required block that cannot yet be modelled is a named BLOCKER. Resolve its model or source data, or explicitly mark the complete-reference run BLOCKED; do not silently omit it and call the reduced circuit complete.
- Measure internal stages in situ by observing node voltages/currents while the entire circuit remains connected. Voltage probes must not materially load the node. If current sensing requires an inserted element, document its value and demonstrate that it does not materially change the operating point or transfer.
- Do not infer a block's independent performance from an in-situ node measurement; report the actual loaded transfer under the complete amplifier conditions.
- Use only the defined external stimulus, controls and real system interfaces. No artificial interstage sources, arbitrary substitute loads or test-only terminations in the canonical reference deck.
- Keep any diagnostic/reduced fixture in a separate file and label it DIAGNOSTIC ONLY. It cannot provide acceptance evidence for the complete reference.

## 1. DC operating point

- Run the complete connected amplifier, not isolated idealized blocks alone.
- Record node voltages, branch currents, dissipation and device operating regions.
- Check supply sag and interaction between stages.
- Compare against source-derived expectations and component/device ratings.

## 2. AC response

- Measure channel gain and frequency response at documented input, control settings and load.
- Include coupling networks, tone network, output stage, transformer/load and NFB.
- Record low-, mid- and high-frequency response, not only a single midband gain.
- Retain all blocks connected and measure both channel routes under the same complete-system conditions.

## 3. Transient and nonlinear behaviour

- Test small-signal and progressively larger input levels.
- Record clipping onset, waveform symmetry, recovery, blocking/grid-current effects where represented, and supply modulation.
- State model limitations; do not infer physical effects absent from the models.

## 4. Output stage, transformer and load

- Verify primary/secondary ratios, winding resistance, DC current assumptions and load reflection.
- Examine output power, waveform, dissipation and transformer voltage/current stress.
- Compare candidate transformer operating conditions in the complete amplifier.
- Explicitly list omitted transformer phenomena (for example leakage inductance, interwinding capacitance and core nonlinearity).

## 5. NFB and stability

- Verify feedback polarity and loop closure.
- Measure loop gain/return ratio using a documented injection method.
- Report phase margin, gain margin and closed-loop peaking where the model supports meaningful results.
- Check stability across load and component/device corners.

## 6. Tolerance and sensitivity

- Define min/typ/max values with provenance.
- Run one-at-a-time sensitivity for influential parts, followed by justified corner/Monte Carlo studies.
- Include tube/device spread, passive tolerances, supply variation and transformer parameters.
- Do not tune the nominal circuit to hide a corner-case failure.

## 7. Replacement studies (only after complete-reference freeze)

- No semiconductor substitution or factory-block removal begins until the complete tube reference has passed its declared validation gates and its decks/logs/models are frozen.
- Replace exactly one functional block at a time; all other original blocks remain connected and retain their real loading.
- Preserve the replaced block's actual input and output interfaces. Do not use ideal sources or dummy loads in place of neighbouring blocks.
- Compare gain, frequency response, headroom, clipping character, impedances, supply interaction and stability against the frozen complete-reference result.
- Preserve baseline decks and results unchanged. Every replacement variant receives its own version and evidence record.

## Result labels

- **PASS** — test executed and acceptance criteria met.
- **FAIL** — test executed and criteria not met.
- **BLOCKED** — cannot run or interpret due to a named dependency.
- **NOT RUN** — no execution has occurred.

Every report must include date, simulator/version, file hashes or commit, model sources, test conditions and raw output/log location.
