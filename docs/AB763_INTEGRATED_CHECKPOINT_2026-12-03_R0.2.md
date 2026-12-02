# AB763 integrated-reference checkpoint — R0.2 switching correction / R0.3 tremolo repair

**Checkpoint date:** 2026-12-03  
**Repository:** miloszcichecki/Cucumber---peeling  
**Branch:** main  
**R0.1 restore checkpoint:** docs/AB763_INTEGRATED_CHECKPOINT_2026-12-03_R0.1.md  
**R0.1 baseline deck:** circuits/AB763_FACTORY_REFERENCE_FULL_R0.1.cir (preserve unchanged)  
**R0.2 Vibrato deck (switch corrections):** circuits/AB763_FACTORY_REFERENCE_FULL_R0.2_VIBRATO.cir  
**R0.2 Normal deck (switch corrections):** circuits/AB763_FACTORY_REFERENCE_FULL_R0.2_NORMAL.cir  
**Current corrected measurement commits:** 3d634ea5778e27342c08e70761298ba4eabe6a00 (Vibrato), 1fa7b32c6ddeab80ed490ee5d21135d5c4e4c019 (Normal)  
**R0.2 initial run:** workflow run 33, id 46993147154, commit 703d36086818be247463a8f52498606fa42de118; solver job failed only because two diagnostics used unsupported current-vector syntax and one differential-voltage measurement was not declared as a vector. The deck still produced the circuit data and all preceding measurements.

## R0.2 switch-state corrections

R0.1 switch controls were reversed for normalled input jacks and pedals. R0.2 corrects:
- active Input 1 NORMAL contact = open (control 0 V);
- empty Input 2 NORMAL contact = closed to ground (control 1 V);
- same logic for both Normal and Vibrato channels;
- Vibrato pedal closed-to-ground = oscillator enabled (control 1 V);
- Reverb pedal open = wet return enabled (control 0 V).

These states now match the switch model threshold and the factory jack/footswitch functions.

## R0.2 circuit observations (run 33, Vibrato input)

The integrated run reached the settled window and produced:
- Vibrato input = 7.071 mV RMS (10 mV peak sine);
- output = 1.562 V RMS in the settled window (includes all residual ripple and startup terms; use AC-only component extraction for final gain);
- tank-port current = 2.788 mA RMS;
- tank output = 5.875 mV RMS / approximately 18.3 mVpp;
- V4A recovery-grid signal ≈5.743 mV RMS / approximately 17.9 mVpp;
- V4B grid signal ≈33.2 mV RMS;
- heater and HT operating values remain close to the R0.1 baseline.

The wet path is no longer effectively zero after the reverb pedal state was corrected. Its gain and spectral transfer still need validation against an identified tank and transformer.

## R0.2 unresolved issues

1. Tremolo oscillator still does not sustain. In the 1.5–1.6 s window, V5A grid is only about 2.1 mVpp; TOSC1 is about 48.6 mVpp; TOSC3 is about 2.1 mVpp. The V5A plate is conducting (average about 264.7 V), so the oscillator is no longer cut off by the footswitch, but the feedback ladder is not providing the required oscillation.
2. The R0.1/R0.2 oscillator netlist incorrectly placed the 3 MΩ Speed rheostat in series with the signal path between the first and second ladder nodes. The factory functional description places the Speed rheostat plus 100 kΩ fixed resistor as a shunt branch from the first ladder node toward ground. The second 0.01 µF capacitor must continue from that first ladder node to the middle node; it must not start after the Speed rheostat. Rewire as:
   - V5A plate → 0.02 µF → first ladder node;
   - first ladder node → (3 MΩ-RA Speed rheostat + 100 kΩ fixed resistor in series) → ground;
   - first ladder node → 0.01 µF → middle node;
   - middle node → 1 MΩ → footswitch line;
   - middle node → 0.01 µF → V5A grid;
   - V5A grid → 1 MΩ → footswitch line;
   - footswitch line → 2.2 MΩ → raw negative bias.
3. V5B grid should be driven directly from the ladder middle node. The extra 100 kΩ series feed and separate 1 MΩ ground return in R0.1/R0.2 should be removed unless a direct C-FD terminal trace proves otherwise; the middle-node 1 MΩ footswitch-line return is the documented grid reference.
4. The R0.1 neon model is a smooth current source without strike/extinction hysteresis, and its 10 MΩ bleeder is connected to ground. The source topology calls for the 10 MΩ bleeder across the 100 kΩ + neon path, from node B to V5B plate. R0.3 should model an NE-2-like strike/hold window (approximately 76 V strike / 58 V hold) with a hysteretic switch and a bounded LDR response.
5. The R0.2 diagnostics are corrected in the latest deck commits: tank-port differential voltage is first defined as a vector; bias branch currents are calculated from node-voltage differences divided by 220 kΩ; stage/mixer/PI RMS values have their DC means removed before AC RMS is reported. The new workflow results must be checked before using these values.

## R0.3 next work

- Preserve R0.1 and R0.2 files and artifacts; do not overwrite either baseline.
- Create new R0.3 Normal and Vibrato decks with the corrected Speed shunt topology and direct V5B grid connection.
- Correct neon bleeder from B to V5B plate and implement strike/hold hysteresis.
- Implement a first-order LDR response with a dark resistance near 4 MΩ, illuminated resistance near 500 Ω, and approximately 25–35 ms response time as an explicit behavioural surrogate.
- Run 5–10 s startup transients and measure oscillator frequency, V5A grid/plate swing, V5B grid/cathode/plate, neon current, LDR resistance and Vibrato-channel gain modulation.
- Verify that Normal channel remains unmodulated and that Vibrato modulation reaches its mixer branch.
- Correct R0.2 measurement syntax errors and run independent Normal/Vibrato channel signal tests.

## Source boundary

Factory C-FD schematic/layout remain the primary authority. For the specific Speed rheostat function and oscillator ladder, the independent AB763 functional explanation is a cross-check only:
https://bench.swellamps.com/preamp-vibrato-1x15-1964/ (parts and oscillator explanation, especially the Speed rheostat from the first ladder node toward ground and the middle-node V5B grid feed). Do not use the different Deluxe/Pro/Bandmaster values in place of Twin C-FD values.

## Restore point

This document plus the immutable R0.1 deck and current R0.2 decks form the recovery point. Do not mark the Twin reference complete until both channels, wet reverb, self-running tremolo, PI/NFB, output quartet, OT/speaker load and all switch states pass measured tests.
