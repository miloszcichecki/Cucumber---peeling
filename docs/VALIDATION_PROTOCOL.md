# Validation protocol

No result is a PASS until the exact deck, simulator/version, model set, conditions and relevant output are retained.

## 0. Reconstruction integrity

- Trace every component and connection to an identified schematic/source.
- Verify tube pin numbering, device models, supply rails, grounds and transformer winding polarity.
- Check coupling/bypass capacitor polarity where applicable.
- Record assumptions and unresolved ambiguities before simulation.

## 1. DC operating point

- Run the complete connected amplifier, not isolated idealized blocks alone.
- Record node voltages, branch currents, dissipation and device operating regions.
- Check supply sag and interaction between stages.
- Compare against source-derived expectations and component/device ratings.

## 2. AC response

- Measure channel gain and frequency response at documented input, control settings and load.
- Include coupling networks, tone network, output stage, transformer/load and NFB.
- Record low-, mid- and high-frequency response, not only a single midband gain.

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

## 7. Replacement studies (only after reference freeze)

- Replace one functional block at a time.
- Keep the rest of the circuit and its real loading connected.
- Compare gain, frequency response, headroom, clipping character, noise-relevant impedances, supply interaction and stability.
- Preserve baseline decks and results unchanged.

## Result labels

- **PASS** — test executed and acceptance criteria met.
- **FAIL** — test executed and criteria not met.
- **BLOCKED** — cannot run or interpret due to a named dependency.
- **NOT RUN** — no execution has occurred.

Every report must include date, simulator/version, file hashes or commit, model sources, test conditions and raw output/log location.
