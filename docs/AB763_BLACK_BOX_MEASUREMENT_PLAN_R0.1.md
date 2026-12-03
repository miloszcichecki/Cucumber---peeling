# AB763 black-box measurement and block-replacement plan — R0.1

**Date:** 2026-12-03  
**Purpose:** characterize the original Fender Twin Reverb AB763 as a measurable reference so each functional block can later be replaced independently by a discrete semiconductor implementation.  
**Canonical baseline:** R0.7 NORMAL and VIBRATO integrated decks on `main`; preserve them unchanged.  
**Scope authority:** accepted repository decisions D-001 through D-015. The factory reference includes both channels, reverb, tremolo, shared supply, PI, output stage, OT, NFB and frequency-dependent speaker load.

## 1. Design rule: characterize interfaces, not just internal nodes

Every replaceable block must be characterized as a two-port (or multi-port where controls, power, modulation or feedback are involved). A replacement is not accepted merely because its unloaded gain curve resembles the tube block.

For each block record:

- DC operating point and supply/current draw;
- input and output impedance versus frequency;
- complex transfer function (magnitude and phase);
- output waveform and distortion versus input level;
- clipping thresholds, asymmetry and recovery/blocking behaviour;
- dependence on source impedance, load impedance, supply voltage and control position;
- noise/hum only where the model contains validated noise sources;
- parameter spread and sensitivity to upstream/downstream loading.

For every result record deck commit, exact circuit file, ngspice version, control settings, input amplitude/frequency, load, measurement window, raw data artifact and calculation script/version.

## 2. Functional block inventory and required measurement ports

| Block ID | Original AB763 function | Input boundary | Output boundary | Required extra observations |
|---|---|---|---|---|
| PWR | HT rectifier, reservoir, choke and B/C/D rails | TR1 HT secondary equivalent | B+, B, C, D rails | rectifier currents, ripple, startup, sag, source impedance |
| BIAS | negative bias supply and balance network | bias secondary equivalent | NBIAS and four G1 returns | ripple, adjustment range, branch currents, startup |
| HEAT | heater supply/reference | 6.3 VAC winding | every socket heater pair | heater voltage, reference, heater-cathode voltage |
| IN-N | Normal channel input/jacks | jack TIP/SLEEVE | V1A grid | input impedance, jack states, 68 kΩ branches |
| IN-V | Vibrato channel input/jacks | jack TIP/SLEEVE | V2A grid | same as IN-N |
| PRE-N | V1A and V1B | V1A grid | V1B plate / dry mix feed | each triode plate, grid, cathode, interstage coupling |
| PRE-V | V2A and V2B | V2A grid | V2B plate / Vibrato dry feed | each triode plate, grid, cathode |
| TONE-N | Normal three-control tone stack + Bright/Volume | V1A plate | V1B grid | control taper, insertion loss, source/load dependence |
| TONE-V | Vibrato three-control tone stack + Bright/Volume | V2A plate | V2B grid | same as TONE-N |
| REV-DRV | V3 paralleled 12AT7 and TR4 | VIB dry/send node | tank input port | each section current, combined drive, transformer ratio/phase/source Z |
| REV-TANK | external spring tank | tank input | tank output | two-port transfer, impedance, decay; current surrogate is provisional |
| REV-REC | V4A recovery and V4B dry/wet mix | tank return + dry path | V4B plate / INT_TOP | separate dry/wet transfer, grid loading, shared cathode |
| TREM | V5 oscillator, lamp driver and LDR | bias/HT, speed, footswitch | LDR resistance at modulation node | oscillator frequency/amplitude, lamp state, LDR R(t), modulation depth |
| MIX | channel/reverb summing and coupling network | Normal/Vibrato/reverb feeds | PI input | summing losses, crosstalk, input Z |
| PI | V6 12AT7 long-tailed pair | PI input + NFB return | both antiphase plate outputs | balance, gain, phase, tail current, grid currents |
| OUT | four 6L6GC, screen resistors and bias returns | two PI outputs, B+, screen rail, bias | OT primary terminals | per-valve Ia, Ig1, Ig2, plate/screen dissipation, crossover |
| OT | TR3 125A29A surrogate | primary ends/centre tap | secondary hot/return | ratio, phase, leakage, winding loss, saturation proxy |
| NFB | speaker-derived feedback network | secondary hot | PI cold-grid/tail network | loop gain, phase, stability, sensitivity to load |
| LOAD | two-speaker cabinet interface | output secondary | electrical speaker load | complex Z(f), voltage/current/power, speaker-variant corners |

## 3. Tube identity and model fidelity gate

Factory socket types must remain explicit:

- V1, V2, V4: 7025.
- V3 and V6: 12AT7.
- V5: 12AX7.
- V7–V10: 6L6GC.

The current R0.7 deck instantiates the 12AX7 behavioural model at 7025 positions. This is a declared model proxy, not a proof of exact 7025 equivalence. Before final tube-reference acceptance, add an explicitly named 7025 model or a source-justified 7025/12AX7WA model variant, and document its source, fit residual and operating envelope. Do not silently relabel a generic 12AX7 as an exact 7025.

The imported v0 tube models do not implement positive control-grid conduction. The current R0.7 decks therefore cannot be used to claim valid grid current, grid clipping, blocking or recovery. Build instrumented copies with current-sense elements and validated grid-current branches only after the exact-type source data have been established. Do not change canonical decks for exploratory instrumentation.

## 4. Measurement fixture strategy

Create separate, versioned instrumented decks; never overwrite canonical R0.7 decks or historical AC fixtures.

### 4.1 DC operating point
For both channels and the shared stages, record:
- every tube electrode voltage relative to chassis and relative to cathode;
- branch current for each plate, cathode, screen and bias-return path;
- plate and screen dissipation per output valve;
- supply rails and ripple after startup;
- heater voltage and heater-cathode differential.

Insert 0 V current-sense sources in series with the individual electrode leads in the instrumented copy. For a triode, put the grid sensor directly between the external grid network and the subcircuit G pin. For each 6L6GC, separately sense G1 and G2; never infer G1 current from G2 screen current. Confirm current sign convention in the test fixture with a known resistor before interpreting signs.

### 4.2 Small-signal AC
At each block boundary:
- sweep 10 Hz–100 kHz initially, with denser points through the audio band;
- use a small input that has first been proven to keep every relevant stage in its linear region;
- measure complex Vin, Iin, Vout and Iout;
- calculate Zin=Vin/Iin, Zout using a small-signal load perturbation, and H=Vout/Vin;
- repeat with the real upstream source impedance and real downstream load, then with bounded load/source sweeps.

The previously completed 100 Hz / 1 kHz / 10 kHz AC/transient comparison and the earlier FFT/RMS work are retained. Do not rerun them as a substitute for this block interface matrix.

### 4.3 Large-signal and dynamic
For each block, sweep input level logarithmically from the linear region through clipping and recovery. At minimum capture:
- transfer curve and positive/negative peak limits;
- gain compression versus input;
- THD and harmonic spectrum;
- output DC shift during overload;
- grid current (where applicable);
- blocking time constant and recovery envelope;
- dependence on preceding coupling capacitor and following grid-leak/load;
- supply sag and modulation interaction.

For output-stage work, record each 6L6GC independently, not only the pair/quartet total. Separate plate current, screen current and control-grid current. The RCA AB1/AB2 tables are operating-class reference points, not a substitute for the Twin's actual time-domain G1 current waveform.

### 4.4 Source/load and interaction tests
For each block repeat at:
- actual preceding block output impedance;
- actual following block input impedance;
- a documented lower/nominal/upper source and load impedance;
- actual rail voltage plus bounded rail variation;
- minimum, nominal and maximum relevant control positions.

Also perform a connected-system validation after every block substitution. A discrete replacement must be tested both in isolation and in the original surrounding circuit because the neighbouring blocks' loading and DC paths are part of the sound and operating point.

## 5. Acceptance criteria for a future discrete replacement

No universal numeric tolerance is imposed before the original reference measurements exist. Establish reference envelopes first. Then compare a candidate block against the tube block under identical boundary conditions.

Report, at minimum:
- DC bias and current draw differences;
- gain and phase error versus frequency;
- Zin/Zout error versus frequency;
- THD and harmonic distribution versus level;
- clipping threshold and polarity asymmetry;
- recovery time and DC blocking shift;
- sensitivity to source/load and supply corners;
- effect on complete-system response, stability and output power.

A replacement may intentionally differ, but each difference must be explicit, measured and approved rather than hidden by a single gain/EQ match.

## 6. Execution order

1. **Freeze and index R0.7 evidence** — already completed tests remain immutable; identify missing raw artifacts and scripts.
2. **Reference DC audit** — collect all tube electrode voltages, rail voltages, currents, dissipation and heater conditions for NORMAL and VIBRATO states.
3. **Instrument current sensing** — create separate instrumented copies; validate sensor polarity and confirm that insertion does not materially shift the operating point.
4. **Per-block AC matrix** — measure H(f), phase, Zin(f), Zout(f) under actual connected loads.
5. **Dynamic modulation** — characterize LDR/tremolo and in-scope reverb independently, then connected.
6. **Large-signal matrix** — preamp/tone, reverb driver/recovery, PI, output quartet, OT/load; include grid conduction and blocking only after model validation.
7. **Production corners** — component tolerances, exact tube-type variation, tube-section mismatch, supply and speaker variants.
8. **Discrete replacement, one block at a time** — preserve all reference decks; compare isolated block and complete connected system after each substitution.

## 7. Completed inventory and immediate next task

The R0.7 instance and measurement-coverage inventory is now recorded in [AB763_R0.7_MEASUREMENT_COVERAGE_AUDIT_R0.1.md](AB763_R0.7_MEASUREMENT_COVERAGE_AUDIT_R0.1.md). It confirms existing settled-window measurements for tube plate branches, output-valve plate currents (1 Ω sense resistors), output-valve screen currents (470 Ω drops), electrode voltages, supply rails, tremolo/LDR and selected signal nodes. It also confirms that no valid positive G1 current is available from the current v0 tube models.

Do not start by inventing grid-current values. Next build a source-backed **R0.8 settled-DC/electrode-current audit** from separate copies of the R0.7 decks:

1. preserve the real rectifier and ripple behaviour; use the existing 2.8–3.0 s settled transient window for DC averages rather than treating zero-crossing AC supply sources as valid .op DC supplies;
2. export every tube electrode voltage and supply node in the settled window;
3. add direct series current probes in separate instrumented copies for triode P/G/K and 6L6GC P/G2/G1/K, without double-counting the existing 1 Ω output plate sensors;
4. probe the two paralleled V3 12AT7 sections individually and compare their sharing;
5. compare instrumented versus original R0.7 node voltages and supply currents; publish only if instrumentation perturbation is negligible;
6. keep grid current marked model-unavailable until an exact-type conduction law is sourced and validated.

**Status:** measurement architecture defined; tube-instance and existing-measurement inventory COMPLETE; R0.7 baseline preserved; full block two-port matrix NOT YET RUN; R0.8 electrode-current audit is the next execution gate.
