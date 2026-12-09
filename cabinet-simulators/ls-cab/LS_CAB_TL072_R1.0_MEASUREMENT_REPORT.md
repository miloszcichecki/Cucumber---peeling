# LS-Cab TL072 model run R1.0 — measured AC result

Run: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/48201647943  
Branch: `experiment/ls-cab-spice-twin-method-r0.1`  
Commit simulated: `1c76e7936dc773ae7d4bb4109ddb287f7cca9752`  
Simulator: ngspice 45.2, Ubuntu GitHub Actions  
Sweep: AC, 20 Hz–20 kHz, 40 points/decade, 121 points  
Amplifiers: six sections modelled with the TI TL072/TL072A/TL072B 1989 macromodel (SLOJ067 source file mirror; five-pin order IN+, IN−, V+, V−, OUT).  
Supply: 9 V single supply; 22 kΩ / 22 kΩ midpoint divider with the listed bypass capacitors.  
Input trim: 500 kΩ modelled as 250 kΩ / 250 kΩ (50% wiper placeholder).  
Output load: 1 MΩ placeholder because the source PDF does not specify instrument input impedance.

## Nominal simulated response

| Frequency | Gain (dB) | Phase |
|---:|---:|---:|
| 20 Hz | -50.12 | +47.87° |
| 30 Hz | -40.98 | +23.71° |
| 50 Hz | -30.21 | -5.19° |
| 100 Hz | -16.04 | -60.50° |
| 200 Hz | -13.38 | -177.99° |
| 500 Hz | -20.44 | +141.29° |
| 1 kHz | -22.27 | +120.44° |
| 2 kHz | -23.99 | +66.21° |
| 5 kHz | -41.30 | -66.98° |
| 10 kHz | -56.83 | -53.81° |
| 20 kHz | -75.26 | -115.72° |

Peak: -10.89 dB at 149.98 Hz.

## What was corrected

The A3.1 section is a unity follower: its inverting input is tied directly to its output. R20 (150 Ω) connects the C18/R17 junction to that output/inverting-input node. This connection was corrected after zooming the original schematic.

## Tolerance handling

User-approved resistor assumption: metal-film 1/4 W, ±1%. This run uses nominal resistor values. A ±1% Monte Carlo/corner run has not yet been executed, so the table is a nominal response, not a tolerance envelope. The PDF gives capacitor technologies and ratings but not tolerance grades; no capacitor tolerance was silently invented in this run.

## Comparison and limitations

The plotted green LS-Cab trace on page 1 is a raster graph, not exported measurement data. Its vertical calibration and the measurement source/load are not fully documented. The simulated curve's relative shape currently does not reproduce the broad near-flat 0.5–5 kHz region visible in the green trace: this is a real mismatch in this transcription/model run, not proof that the author's graph is false.

Remaining uncertainty to resolve before claiming a one-to-one reproduction:
- independently audit the node-by-node transcription of A1.1 through A3.2 against the schematic and PCB copper routing;
- establish the actual trimmer setting and source/output measurement impedance;
- check the 1989 TI TL072 macro-model's behaviour on the 9 V single-supply operating point (its header nominalizes the model at ±15 V, while the actual device data sheet allows 7 V minimum total supply);
- execute the requested ±1% resistor tolerance sweep.

**Conclusion:** this is the first run using a TL072 macromodel rather than an ideal amplifier. It is a useful measured engineering result, but not yet a validated exact reproduction of the published LS-Cab graph. Do not infer the graph is false from this result.
