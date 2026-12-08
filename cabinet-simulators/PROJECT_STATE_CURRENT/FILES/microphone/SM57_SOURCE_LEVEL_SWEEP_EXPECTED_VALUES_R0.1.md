# SM57 source-level sweep — analytical expected values R0.1

Basis:
- Open-circuit sensitivity: -56.0 dBV/Pa = 1.584893 mV RMS at 1 Pa, 1 kHz.
- Source resistance: 310 Ω.
- Receiver load: 100 kΩ.
- Pressure ratio relative to 94 dB SPL: 10^((L-94)/20).
- Load ratio: 100000/(100000+310) = 0.99690958.

| SPL-equivalent | Open-circuit RMS | Loaded RMS (100 kΩ) | Loaded peak |
|---:|---:|---:|---:|
| 94 dB | 1.5849 mV | 1.5800 mV | 2.2345 mV |
| 100 dB | 3.1623 mV | 3.1525 mV | 4.4583 mV |
| 110 dB | 10.0000 mV | 9.9691 mV | 14.0984 mV |
| 120 dB | 31.6228 mV | 31.5250 mV | 44.5832 mV |
| 130 dB | 100.0000 mV | 99.6910 mV | 140.9843 mV |
| 140 dB | 316.2278 mV | 315.2505 mV | 445.8315 mV |

These values are analytical expectations for the exact -56.0 dBV/Pa deck constant. A rounded 1.6 mV/Pa sensitivity convention produces values about 0.082 dB higher; do not treat that rounding difference as a circuit error.

## Acceptance checks for the ngspice run
1. The six measured RMS values should agree with the loaded RMS column within 0.1% (numerical integration tolerance).
2. The 140 dB case should have peak magnitude about 445.8 mV.
3. Changing RLOAD from 100 kΩ to 10 kΩ should change the level by the divider ratio 10k/(10k+310) = 0.969932 (about -0.265 dB), without changing the open-circuit source setting.
4. This verifies only the nominal source impedance/level interface. It does not validate acoustic response, maximum SPL, capsule distortion, or the physical active-filter circuit.

The deck has not yet been executed by ngspice in the current environment; these are calculated reference values, not reported simulation results.
