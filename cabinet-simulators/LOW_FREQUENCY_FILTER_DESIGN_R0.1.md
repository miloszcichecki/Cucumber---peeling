# CAB FENDER — low-frequency filter design and ngspice validation R0.1

**SPICE deck:** `CAB_FENDER_LOW_FREQUENCY_FILTERS_R0.4.cir`  
**Workflow:** [47701309445 — PASS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47701309445)  
**ngspice:** 45.2  
**Board target:** one 60 × 90 mm card, two independent signal paths; supply and ground may be shared.

## 1. Twin Reverb 2×12 — low-frequency path

The target is the first-order low-frequency dipole envelope of a generic 0.50 m open-back path (fc = 109.18 Hz) multiplied by the C12N free-air second-order resonance (113 Hz, Q = 1.02). No microphone, room, axis or spatial comb terms are included.

| Stage | Topology | THT values | Nominal result |
|---|---|---|---|
| HP1 | RC high-pass | R = 31.0 kΩ, C = 47 nF | 109.23 Hz |
| Buffer | Unity follower | ideal op-amp model in current deck | isolates HP1 from HP2 |
| HP2 | Sallen-Key high-pass | R1 = R2 = 63.4 kΩ; C1 = C2 = 22 nF; Rf = 102 kΩ; Rg = 100 kΩ | fc = 114.11 Hz, Q = 1.0204, K = 2.02 |
| Level trim | Passive divider | Rs = 9.09 kΩ, Rsh = 10 kΩ, load = 100 kΩ | passband gain approximately +0.09 dB |

The input buffer is necessary: the first unbuffered prototype showed that the HP2 network loaded the HP1 RC node and shifted the low-frequency response. R0.4 inserts a unity follower before HP2.

## 2. Tweed Bassman 4×10 — low-frequency path

The target is the Small fourth-order vented-box transfer function using the provisional Vb = 75.4 L, Fb = 80 Hz, P10R Fs = 97 Hz, Qts = 1.62, and enclosure loss factor QL = 7. The two complex pole pairs are implemented as two MFB high-pass sections. The free-air P10R high-pass is not cascaded separately; it is already included in the vented-box transfer function.

| Stage | Topology | THT values | Nominal result |
|---|---|---|---|
| HP4-A | MFB high-pass, inverting | C1 = C2 = C3 = 56 nF; R1 = 5.70 kΩ; R2 = 640 kΩ | fc = 47.055 Hz, Q = 3.532, high-frequency gain = −1 |
| HP4-B | MFB high-pass, inverting | C1 = C2 = C3 = 33 nF; R1 = 3.43 kΩ; R2 = 249 kΩ | fc = 165.029 Hz, Q = 2.840, high-frequency gain = −1 |
| Output | Unity buffer | ideal op-amp model in current deck; 100 kΩ load | two inversions cancel |

The two MFB sections reproduce the strong upper-bass resonance implied by the P10R/ported-box parameters. The model's peak is approximately +9.6 dB around 169 Hz relative to the high-frequency asymptote. It is intentionally not flattened.

## 3. ngspice R0.4 results

The workflow performs a 401-point impedance sweep for the driver arrays and a 331-point AC sweep for the low-frequency filter blocks.

### Filter target comparison

All levels below are measured relative to each channel's own 1 kHz result.

| Frequency | Twin target | Twin SPICE error | Bassman target | Bassman SPICE error |
|---:|---:|---:|---:|---:|
| 40 Hz | −26.787 dB | −0.181 dB | −18.486 dB | +0.008 dB |
| 50 Hz | −20.997 dB | −0.184 dB | −9.435 dB | −0.029 dB |
| 70 Hz | −12.424 dB | −0.181 dB | −8.808 dB | −0.021 dB |
| 80 Hz | −9.209 dB | −0.172 dB | −7.266 dB | −0.022 dB |
| 100 Hz | −4.567 dB | −0.127 dB | −3.363 dB | −0.027 dB |
| 113 Hz | −2.697 dB | −0.088 dB | −0.543 dB | −0.026 dB |
| 150 Hz | −0.500 dB | −0.009 dB | +7.767 dB | −0.042 dB |
| 200 Hz | −0.005 dB | +0.013 dB | +7.519 dB | +0.011 dB |
| 250 Hz | +0.048 dB | +0.012 dB | +4.339 dB | +0.010 dB |
| 500 Hz | +0.017 dB | +0.003 dB | +0.759 dB | +0.002 dB |
| 1 kHz | 0.000 dB | 0.000 dB | 0.000 dB | 0.000 dB |

- Twin maximum absolute response error over the checked points: **0.184 dB**.
- Bassman maximum absolute response error over the checked points: **0.042 dB**.
- Absolute passband gains into 100 kΩ at 1 kHz: Twin **+0.094 dB**, Bassman **+0.243 dB**.
- Inter-channel level difference at 1 kHz: **0.149 dB**.

**Acceptance for this block:** PASS. The two low-frequency paths meet their separate model targets within 0.5 dB (Twin) and 0.3 dB (Bassman), and their 1 kHz gains match within 0.5 dB.

## 4. Tolerance screening

A 100,000-run Monte Carlo screen was performed using independent 1% resistor and 5% capacitor tolerances. Percentile ranges below are 1st–99th percentiles, not absolute worst-case guarantees.

| Section | Q range | fc range |
|---|---:|---:|
| Twin Sallen-Key HP2 | 0.964–1.083 | 109.3–119.4 Hz |
| Bassman MFB HP4-A | 3.435–3.627 | 45.1–49.2 Hz |
| Bassman MFB HP4-B | 2.763–2.916 | 158.0–172.6 Hz |

The Bassman MFB realization is materially less sensitive in Q than the initial high-Q Sallen-Key experiment. The frequency spread remains consistent with the vintage-tolerance design philosophy, but full response-corner analysis is still required.

## 5. Limits of this PASS

The current SPICE deck uses idealized high-gain voltage-controlled op-amp sources. It validates the linear component-network transfer functions, not a build-ready circuit.

Still open:
- select the actual op-amp and import its manufacturer SPICE macromodel;
- confirm the supply rails and input/output level envelope;
- run finite-GBW, phase-margin, noise and transient checks;
- perform full tolerance corners including correlated/matched capacitor pairs;
- design the low-mid shaping, presence/breakup features and upper-frequency roll-off;
- re-check final output gain after all EQ sections are added;
- complete both full paths, then release the schematic, BOM and 60 × 90 mm PCB.

The Bassman net volume and port geometry are still provisional. The filter block is not a complete cabinet simulator and is not released for PCB fabrication.
