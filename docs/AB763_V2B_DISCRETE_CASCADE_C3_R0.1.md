# AB763 V2B discrete cascade C3 — bias and gain correction R0.1

**Date:** 2026-12-03  
**Status:** SIMULATION CANDIDATE — NOT ACCEPTED  
**Parent:** C2 official-model run [47162299313 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47162299313)  
**Supply:** common ±15 V  
**Topology:** same physical 2N5088 cascade; correct shared-node bias, load-cell headroom and gain.

## Reused reference evidence

No original tube-reference tests are repeated. The existing R0.8 settled electrode report gives the VIBRATO reference KA=2.1726 V and V1B/V2B plate currents about 1.32478 mA each. The accepted M-030 load-equivalent parameters remain 1.324642 mA DC and 58.194 kΩ incremental plate-to-cathode resistance. The existing V2B two-port report supplies the 1 kHz gain/phase and complex Zin/Zout targets.

## Why C3 is necessary

C2's official-model run measured:
- KA=2.148968 V;
- physical Normal load-cell current=1.161233 mA (target about 1.32478 mA);
- V2B1 current=1.452689 mA (target about 1.32478 mA);
- QNLOAD VCE=0.103663 V, so the transistor is near saturation and cannot be accepted as a robust active-region load element;
- loaded gain=297.1249 V/V (target271.9 V/V).

C3 changes only bias and gain-setting resistors and adds one physical collector-headroom resistor. The first-order values are:
- PNP source emitter resistor 3.95 kΩ;
- NPN sink base-feed resistor 230 kΩ;
- physical PN1 pull-up 1 MΩ to +15 V;
- V2B1 emitter resistor 1.3 kΩ;
- V2B2 collector resistor 9.15 kΩ;
- AC shunt resistor 61.7 kΩ behind the existing 100 µF capacitor.

These values are hypotheses for the next ngspice run, not frozen BOM values.

## New C3 measurements

The workflow runs the two existing guitar-equivalent transient cases, full V2B gain/Zin and output-Zout fixtures, plus a separate Normal-load differential-impedance fixture. The latter uses a DC fixture source to hold KA at the already measured 2.1726 V and a 1 V AC source between PN1 and KA. Both are test instruments only. The physical product candidate contains only the real ±15 V rails, transistors, resistors and capacitors.

The analyzer reports KA voltage, PNP/NPN load current, VCE for every gain/load transistor, loaded gain, phase, Zin, Zout, load-cell differential impedance and H2–H10 distortion. It rejects a saturated NPN load transistor and missing/near-zero impedance results.

## Scope limits

C3 is still a local screening fixture. It does not yet include the complete accepted M-030 Normal load network's original interelectrode capacitances and 47 nF / 220 kΩ MIX branch, nor the complete M-034 connected dry/reverb downstream boundary. Those physical equivalents must be added before full-connected acceptance. No reference measurement campaign is repeated.

**No C3 PASS is claimed until the actual run and all operating-point/impedance evidence are reviewed.**
