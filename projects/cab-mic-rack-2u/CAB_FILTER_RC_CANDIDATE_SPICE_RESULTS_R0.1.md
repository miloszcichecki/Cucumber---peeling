# CAB-FENDER rounded RC candidate ngspice results R0.1

**Workflow:** https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47697242423  
**Simulator:** ngspice 45.2  
**Deck:** CAB_FILTER_RC_CANDIDATE_AC_TEST.cir  
**Source/load:** 100 Ω source resistance; 100 kΩ output load; 1 V AC source  
**Sweep:** 10 Hz–100 kHz, 100 points/decade, 401 points

## Result

**PASS — section-level ideal-op-amp test**

| Measurement | Twin C12N | Bassman P10R |
|---|---:|---:|
| 1 kHz passband gain | +14.935 dB | +15.067 dB |
| 20 Hz gain | −26.240 dB | −27.026 dB |
| 20 kHz gain | −15.389 dB | −20.267 dB |
| 20 Hz relative to 1 kHz | −41.175 dB | −42.093 dB |
| 20 kHz relative to 1 kHz | −30.324 dB | −35.334 dB |

The difference between calculated unloaded gain and simulated gain includes the 100 Ω source loading of the 2.26 kΩ HP1 resistor. The regression checker now includes that loading term.

## What this PASS covers

- Rounded E96 HP1, HP2 and two LP4 sections parse and execute.
- Both Fender branches are separately instantiated and produce independent output vectors.
- The 1 kHz gain agrees with the rounded stage-gain budget within the checker tolerance.
- Both low- and high-frequency roll-offs are present.

## What this PASS does not cover

- No low-mid attenuation or presence-peak network is included in this deck.
- The ideal VCVS op amps do not validate real device stability, noise, THD, slew, common-mode range, output swing or supply-mode behavior.
- No full target fit is claimed by this section-only deck.
- No tolerance corners are included in this run.
- The Sallen-Key chain's nominal gain is about 15 dB before any final gain allocation. This must be managed before connecting a line-level source, especially in +12 V single-supply mode.
- No cabinet-only acoustic measurement is reproduced; the target remains a provisional geometry scenario.

The HP1/HP2/LP4 values are therefore **candidate section values**, not a released CAB-F1/CAB-F2 circuit or final BOM.

## Rounded component values and calculated poles

| Section | Twin C12N | Bassman P10R |
|---|---:|---:|
| HP1 | 2.26 kΩ / 1 µF → 70.36 Hz | 2.26 kΩ / 1 µF → 70.36 Hz |
| HP2 | 14.0 kΩ / 100 nF → 113.68 Hz; Q ≈ 1.316 | 13.3 kΩ / 100 nF → 119.59 Hz; Q ≈ 1.370 |
| LP4 low-Q | 8.66 kΩ / 2.2 nF → 8.35 kHz; Q ≈ 0.541 | 10.0 kΩ / 2.2 nF → 7.23 kHz; Q ≈ 0.541 |
| LP4 high-Q | same f0; Q ≈ 1.316 | same f0; Q ≈ 1.316 |

The rounded Q values differ slightly from the fitted targets; the component-corner sweep must use the rounded E96 values, not the unrounded fit parameters.
