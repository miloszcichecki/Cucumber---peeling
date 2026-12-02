# AB763 C-FD V5 oscillator and neon/roach terminal closure — R1.36

**Date:** 2026-12-03  
**Primary authority:** Fender Twin Reverb AB763 C-FD schematic and matching C-FD chassis layout.  
**Cross-check only:** AB763 oscillator functional description at https://bench.swellamps.com/preamp-vibrato-1x15-1964/ (do not import other model variants' unrelated values).

## 1. V5 tube allocation and basing

V5 is the factory 12AX7:
- V5A oscillator: plate pin 1, grid pin 2, cathode pin 3;
- V5B lamp driver: plate pin 6, grid pin 7, cathode pin 8;
- heater pins 4 and 5 strapped to one heater leg, pin 9 to the other.

V5A is a self-running phase-shift oscillator. V5B is the neon lamp driver. V5B is not a cathode-follower buffer.

## 2. Oscillator ladder — corrected functional terminal map

The C-FD schematic shows the following three-capacitor feedback ladder:
1. V5A plate pin 1 → 0.02 µF coupling capacitor → first ladder node N1.
2. N1 → 0.01 µF capacitor → middle ladder node N2.
3. N2 → 0.01 µF capacitor → V5A grid pin 2.
4. N2 → 1 MΩ → footswitch/reference junction TFOOT.
5. V5A grid pin 2 → 1 MΩ → TFOOT.

The 3 MΩ-RA SPEED control is used as a variable resistor from the **first ladder node N1 toward ground**, in series with a fixed 100 kΩ resistor. It is a shunt branch from N1 to ground, not a series resistor inserted between N1 and N2. The 0.01 µF second capacitor starts at N1 and continues to N2. This corrects the R0.1/R0.2 SPICE misconnection.

For a reproducible 50% linear-resistance test point, R0.3 uses 1.5 MΩ for the 3 MΩ rheostat plus 100 kΩ in series to ground. The physical reverse-audio taper is not linear; later speed characterization must sweep the actual resistance range and document the taper.

## 3. Footswitch and bias stop/start path

- TFOOT → 2.2 MΩ → raw negative bias-filter reference.
- Vibrato pedal contact CLOSED to ground: oscillator enabled; TFOOT ≈ 0 V.
- Vibrato pedal contact OPEN: TFOOT is pulled negative through the 2.2 MΩ path; oscillator stops.
- The 1 MΩ oscillator-node references return to TFOOT, not to an arbitrary chassis ground.

This agrees with the C-FD pedal annotation and the R1.33 functional jack ledger.

## 4. V5B lamp-driver connection

- V5B grid pin 7 is directly connected to oscillator middle node N2. Do not insert the R0.1/R0.2 100 kΩ series feed between N2 and V5B grid.
- N2 has the 1 MΩ return to TFOOT.
- V5B cathode pin 8 uses the factory 100 kΩ resistor and 25 µF bypass capacitor.
- V5B plate pin 6 drives the neon lamp/100 kΩ feed network from B+ node B.
- The 10 MΩ bleeder is connected across the series combination of the 100 kΩ feed and neon lamp, from B+ node B to V5B plate. It is not a 10 MΩ plate-to-ground resistor.

## 5. Neon and photoresistor model boundary

The C-FD drawing identifies the lamp/LDR optical coupler but does not print a manufacturer part number or its dynamic data. R0.3 uses an explicitly labelled engineering surrogate:
- NE-2-like neon strike ≈76 V, holding/extinction ≈58 V;
- 100 kΩ series current-limiting resistor;
- 10 MΩ bleeder across the feed/lamp path;
- LDR dark resistance ≈4 MΩ, illuminated resistance ≈500 Ω;
- first-order light response ≈25 ms (fall/decay should be separately swept in a later corner run).

The neon is represented by a hysteretic switch plus a 58 V holding-voltage source. The LDR target resistance is a behavioural function of the lamp voltage followed by an RC time constant. This is an integration model, not a validated production roach model.

## 6. R0.1/R0.2 errors and correction status

- R0.1/R0.2 Speed pot was placed in series between N1 and N2: **INCORRECT**.
- R0.1/R0.2 V5B grid was driven through an extra 100 kΩ and had an extra 1 MΩ to ground: **NOT SUPPORTED BY THE FACTORY FUNCTIONAL TRACE**.
- R0.1/R0.2 10 MΩ bleeder was returned to ground: **INCORRECT**.
- R0.3 hard-switch neon attempt reached a timestep-convergence failure and is retained as a failed checkpoint, not a PASS.
- R0.4 full integrated Normal and Vibrato decks run successfully with the corrected N1 shunt, direct V5B grid and B-to-plate 10 MΩ bleeder. The hard switch was replaced by a smooth dynamic lamp-state surrogate with 76 V strike / 58 V hold thresholds to avoid solver discontinuity; the CdS LDR has 5 ms light attack and 100 ms dark recovery.
- R0.4 measured oscillator frequency at the 50% Speed test point: **4.371 Hz**; V5A grid range approximately **−13.7 V to +10.0 V**; lamp-state range approximately **0.000 to 0.987**; neon current approximately **0.392 mA RMS**.
- With the asymmetric LDR model, LDR resistance ranged approximately **66 kΩ to 3.18 MΩ** over the settled window. The measured 4.5 Hz envelope component at the speaker output is approximately **9.2% p-p** for Vibrato input and **0.57% p-p** for Normal input, showing modulation is confined to the Vibrato path to within the residual supply/cross-coupling floor.
- This is a working behavioral integration result, not a validated production roach model. Speed-endpoint sweep, LDR response corners and lamp-production variation remain open.

## 7. Source evidence

- Factory C-FD schematic: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763.pdf
- Factory C-FD layout: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf
- Functional cross-check of Speed rheostat shunt, three-cap ladder, 1 MΩ references, 2.2 MΩ bias stop, V5B grid feed, 100 kΩ/10 MΩ lamp path and LDR endpoints: https://bench.swellamps.com/preamp-vibrato-1x15-1964/
