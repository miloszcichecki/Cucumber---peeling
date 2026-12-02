# AB763 integrated-reference checkpoint — R0.1 verified execution / R0.2 repair gate

**Checkpoint date:** 2026-12-03  
**Repository:** miloszcichecki/Cucumber---peeling  
**Branch:** main  
**Last integrated deck:** circuits/AB763_FACTORY_REFERENCE_FULL_R0.1.cir  
**Last successful workflow:** run 46992246288 (run 29), commit 16a527847a39898332245fc92bfb4e2240fb72b0  
**Artifact:** ab763-ngspice-results, artifact id 15666420106  
**Artifact SHA-256:** abdd75bcb531f468871741b233bfebbface42416acbae829f0229b9700235e52

## What the run proves

ngspice 45.2 executed the integrated transient deck to 1.6 s and emitted the requested datasets. The settled-window (1.5–1.6 s) values in the run log are:
- A = 457.27 V average (reservoir ripple 441.32–472.38 V);
- B = 456.52 V;
- C = 444.47 V;
- D = 406.90 V (406.82–406.98 V);
- raw bias = −59.64 V;
- adjusted output-grid bias bus = −52.08 V;
- heater differential = 6.289 V RMS;
- heater H1 source current = 5.529 A RMS;
- PI hot/cold plate averages = 246.78 V / 277.26 V;
- PI cathode = 92.19 V, tail = 90.27 V;
- reverb driver plate = 438.02 V, recovery/mix plates ≈275.05/275.27 V;
- four output valves' common plate supply = 460 V, screen nodes ≈457.61 V;
- output RMS metric = 0.319 V in the startup-only run; this is not yet a calibrated guitar-input power result.

These are results of the behavioural surrogate model, not measured chassis data.

## R0.1 failures discovered by inspecting waveforms

1. **Input normal-contact polarity is reversed in the deck.** The switch model is ON for control voltage above 0.5 V. An inserted plug must OPEN the jack's TIP-to-ground NORMAL contact, while an empty jack must CLOSE it. R0.1 has active Input 1 controls at 1 V and empty Input 2 controls at 0 V, which shorts the active input and opens the empty jack. Correct active/empty controls to 0 V / 1 V for both channels.
2. **Footswitch states are reversed/inconsistent.** The Vibrato footswitch is a ground-closed enable contact; R0.1's 0 V control leaves it open. Set the enable switch control to 1 V for the closed/enabled state. The Reverb pedal's closed contact mutes the return; set it to 0 V for open/wet-enabled state.
3. **Tremolo does not establish a sustained oscillation.** The exported oscillator nodes show only small residual variation (TOSC1 ≈0.68 Vpp; TOSC2 ≈0.054 Vpp; TOSC3 ≈0.068 Vpp in the settled window), not a healthy low-frequency oscillator. R1.20 specifies 3 MΩ-RA Speed, 100 kΩ reference leg, two 0.01 µF sections, 1 MΩ intermediate/grid-side references and 2.2 MΩ return to raw bias. R0.1 currently uses a 1.5 MΩ series resistor and must be reconciled to the actual pot terminals/trace and startup state. The oscillator must not be replaced by an ideal sine source in the canonical model.
4. **Reverb transfer is not validated.** The integrated deck contains the 500 pF send, paralleled V3 driver, TR4 surrogate, external tank placeholder, V4A recovery and V4B return mix, but the settled return signal at TANK_OUT is only microvolts for the current 10 mV input. Add explicit TR4 secondary voltage/current, tank-port current, tank transfer output and V4A grid/plate measurements; correct the transformer/tank two-port model and recovery scaling against an identified tank or defensible measured transfer data.
5. **Audio test stimulus is not a proper end-to-end validation.** R0.1 uses 10 mV sine at Vibrato Input 1, but the jack contact state shorts it. Normal input source is zero. Repeat input tests only after contact-state correction; test Normal and Vibrato independently, then both channels together.
6. **Bias branch diagnostics need closure.** Settled GHB and GCB averages differ by about 1.56 V despite a common nominal bias adjust. Add current through both 220 kΩ grid-return branches and DC values after the coupling capacitors settle; determine whether this is startup charge, a wiring issue or model limitation before calling output bias balanced.
7. **Power-on and thermal model boundary.** R0.1 uses UIC, idealized heater hot-resistance loads, idealized source and surrogate transformer parameters. A successful transient run does not yet prove tube warm-up, transformer regulation, full-power capability, clipping recovery or cabinet response.

## Immediate R0.2 work

- Save this checkpoint before changing any R0.1 source files.
- Correct the four input NORMAL switch states and both pedal switch states.
- Add separate normal-only and vibrato-only 1 kHz test runs with measured input/output RMS and gain.
- Correct/validate the oscillator component-to-pin topology from R1.20 and factory drawing; add start-up and sustained-oscillation checks over Speed settings.
- Instrument the reverb send/return two-port, diagnose TR4 secondary and tank transfer, then tune only to sourced/measured tank data.
- Add output quartet cathode-current and per-valve plate/screen dissipation measurements; add bias branch currents.
- Preserve the R0.1 decks and artifacts as immutable baseline; write R0.2 as new files until validated.

## Restore point

Use this checkpoint and workflow run 29 as the last known successful execution baseline. The R0.1 deck is executable but is **not a functional PASS** for the complete Twin Reverb. Do not claim completion until all signal paths, switching, oscillator, reverb, output-stage load, NFB stability and operating corners pass their own tests.
