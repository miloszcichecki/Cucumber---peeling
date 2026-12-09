# LS-Cab SPICE reconstruction — first measured pass R0.1

Date: 2026-12-09  
Branch: `experiment/ls-cab-spice-twin-method-r0.1`  
Source: `LS-Cab Build Doc (EN).pdf`, page 2 schematic and page 1 response plot.

## What was run

- Six TL072 sections represented by ideal high-gain voltage-controlled op-amp blocks.
- All visible R/C values transcribed from the published schematic.
- Single-supply 9 V and 4.5 V virtual midpoint.
- 500 kΩ input trim represented at its 50% position.
- 100 kΩ output load.
- AC sweep 20 Hz–20 kHz, 40 points/decade (121 points).
- Executed on GitHub Actions with ngspice 45.2.
- Raw complex response and simulator log uploaded as workflow artifact.

## First-pass measurements

| Frequency | Magnitude | Phase |
|---:|---:|---:|
| 20 Hz | -46.673 dB | +69.17° |
| 50 Hz | -23.023 dB | +3.67° |
| 100 Hz | -10.926 dB | -76.30° |
| 500 Hz | -18.805 dB | +136.02° |
| 1 kHz | -20.590 dB | +120.18° |
| 5 kHz | -37.468 dB | -101.32° |
| 10 kHz | -60.033 dB | +12.27° |
| 20 kHz | -71.426 dB | -79.84° |

Peak: -7.310 dB at 141.6 Hz.

These are absolute small-signal magnitudes for the selected trim and load. They are not yet a validated reproduction of the published green curve.

## Comparison to the PDF plot

The page-1 plot is a raster image with no raw measurement export. The green trace (LS-Cab) was digitized approximately from the plot axes. A vertical offset was fitted because the published plot's absolute reference level is not specified in the document.

The first-pass deck does **not** yet match the digitized trace closely: the broad low/mid-band shape is in the vicinity, but the simulated upper-mid response falls substantially earlier than the published green curve. The approximate RMS residual after vertical alignment is about 9.5 dB; pixel digitization and axis calibration contribute uncertainty, but do not explain the whole discrepancy.

## Status / interpretation

- **SPICE execution: PASS.** ngspice completed the 121-point AC sweep and emitted finite complex data.
- **Schematic transcription: provisional.** This is a hand-transcribed first pass, not an independently checked netlist.
- **Response match: NOT PASSED.** Do not use this deck as proof of LS-Cab accuracy or as a source of component values for the Twin Reverb design.
- **Op-amp fidelity: idealized only.** TL072 finite bandwidth, output swing, noise, slew rate and loading are not yet represented.

Next engineering step is to audit the A1.2/A2.1/A3.1 node connections against the original drawing and re-run the comparison before introducing a real TL072 model. The Fender Twin target and R0.7 baseline remain unchanged.
