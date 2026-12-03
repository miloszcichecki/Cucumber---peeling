# AB763 restore checkpoint — 2026-12-03, R0.7 factory reference

## Repository and current tip

- Canonical repository: `miloszcichecki/Cucumber---peeling`
- Canonical branch: `main`
- Main code/test tip when checkpoint written: `0120fb79c11a4861e9466afd1e4414802be3991a`
- Current canonical circuits:
  - `circuits/AB763_FACTORY_REFERENCE_FULL_R0.7_NORMAL.cir`
  - `circuits/AB763_FACTORY_REFERENCE_FULL_R0.7_VIBRATO.cir`
- R0.6 remains historical. Do not resume the R0.6 tone-stack AC matrix as the current factory-reference response.

## Current state

R0.7 corrects the factory tone-stack topology. The factory-connected path is preserved: Treble lower end to Bass-cap node; Bass rheostat from Bass-cap node to Middle-cap node; Middle rheostat to ground; Bright capacitor switched to the Volume wiper. The representative setting is the CTS 250 kΩ-A 10%-at-50%-rotation taper: Treble 225 kΩ / 25 kΩ, Bass 25 kΩ, Middle 1 kΩ, Volume 900 kΩ / 100 kΩ. Bright ON.

The canonical transient circuits retain dynamic voltage-controlled switch models and the dynamic LDR/tremolo path. AC-only R0.2 fixtures replace mechanical switch models with fixed 0.1 Ω / 1 GΩ equivalents so the small-signal operating state matches the transient topology.

## Completed work — do not repeat

1. **R0.7 full transient:** NORMAL and VIBRATO both reached 3.000000 s in ngspice 45.2. Run [47032494171](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47032494171), artifact 15684193427. The workflow artifact name is stale, but the logs confirm R0.7 circuit file names were executed.
2. **R0.2 full-speaker static AC:** 121-point 10 Hz–100 kHz sweeps completed for both channels. Run [47034242747](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47034242747), artifact 15685396593.
3. **R0.2 4 Ω control AC:** both channels completed. Run [47034242746](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47034242746), artifact 15686090821.
4. **R0.2 full-connected in-situ comparison:** 0.5, 1 and 5 mV peak at 1 kHz; AC/transient output gain difference 0.144–0.160%. Run [47034337554](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47034337554), artifact 15684993742.
5. **R0.2 stage localization:** input grids, preamp stages, PI, output tubes, OT primary and output measured; output difference 0.144% NORMAL / 0.156% VIBRATO. Run [47034337556](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47034337556), artifact 15686105960.
6. Existing isolated 12AX7/12AT7 and 6L6GC AC derivative tests remain completed; do not repeat them.
7. **100 Hz / 1 kHz / 10 kHz frequency extension:** full-connected AC/transient gain agrees within 0.192%; phase agrees within 0.620°. Run [47034953875](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47034953875), artifact 15685044868. The workflow parser was corrected to convert ngspice `vp()` radians to degrees in commit `0120fb79c11a4861e9466afd1e4414802be3991a`; raw data were re-evaluated, and the simulation was not repeated.

## Critical correction history

- R0.6 tone-stack response reports used a simplified-to-ground topology and are superseded by R0.7 factory-connected tone-stack topology.
- R0.7 AC fixture R0.1 used voltage-controlled mechanical switches whose small-signal state did not match the transient state. The empty Input 2 jack contact was effectively open in AC but closed to ground in transient. This caused an apparent ~40% output gain mismatch.
- R0.2 AC fixtures replace closed contacts with 0.1 Ω and open contacts with 1 GΩ. The corrected AC/transient comparison then agrees within 0.161% at 1 kHz.
- The apparent R0.1 mismatch is not evidence of a tube-model failure.

## Acceptance state

- Full R0.7 transient execution: PASS.
- R0.2 full-speaker and 4 Ω static AC execution: PASS.
- Full-connected AC/transient comparison at 100 Hz, 1 kHz and 10 kHz: strong diagnostic agreement (gain delta <0.192%, phase delta <0.620°), but **AC tube-model linearization acceptance remains OPEN**. Do not mark it PASS.
- Full-band phase/AC-transient agreement, dynamic tremolo, large-signal grid current/clipping/blocking, output power/THD and production corners remain OPEN.
- Do not claim hardware readiness.

## Exact next work

1. Review the completed 100 Hz / 1 kHz / 10 kHz gain-and-phase evidence; do not rerun those spot tests or the earlier FFT/RMS assessment.
2. Carry forward the completed R0.6 Middlebrook result without rerunning it: the R0.7 tone-stack correction and AC-only switch-state fixture do not alter the NFB return path, output stage, OT or speaker network. Revisit only if one of those loop elements changes.
3. Validate dynamic LDR/tremolo and any in-scope reverb behaviour separately from the frozen-LDR small-signal fixture.
4. Proceed to large-signal clipping, blocking/recovery, output power/THD and evidence-backed production corners.

## Restore instructions

Resume from this checkpoint and the main code/test tip above. Preserve the completed R0.7 transient, R0.2 static AC, 4 Ω control, 1 kHz amplitude sweep, stage-localization and 100 Hz / 1 kHz / 10 kHz gain-and-phase evidence. Do not restart old FFT/RMS work, repeat isolated tube-model derivative tests or completed spot-frequency tests, rerun the unchanged Middlebrook analysis, overwrite R0.6 historical files, or change canonical R0.7 topology without isolating and documenting a demonstrated discrepancy.
