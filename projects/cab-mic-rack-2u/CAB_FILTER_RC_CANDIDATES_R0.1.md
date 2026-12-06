# CAB-FENDER RC candidate synthesis R0.1

The component arithmetic in CAB_FILTER_RC_CANDIDATES_R0.1.csv maps the provisional fitted HP2 and LP4 poles/Q values into equal-R/C Sallen-Key candidates. These are **not approved values** and are not yet a complete response network: the broad low-mid and presence bell sections still need loaded RC synthesis.

## Nominal candidate mapping

For equal-component Sallen-Key sections:
- `f0 = 1/(2πRC)`
- `Q = 1/(3-K)`
- `K = 1 + Rf/Rg`

### CAB-F1 Twin / C12N
- HP2: 100 nF, R1=R2≈14.09 kΩ, Q≈1.301, K≈2.231. E96 candidate: 14.0 kΩ, Rg=10 kΩ, Rf=12.4 kΩ.
- HP1: 1 µF with 2.26 kΩ gives approximately 70.3 Hz.
- LP4: 2.2 nF and R≈8.735 kΩ gives approximately 8.28 kHz. E96 candidate 8.66 kΩ. Two sections use Q=0.5412 and 1.3065; corresponding gains are approximately 1.152 and 2.235.

### CAB-F2 Bassman / P10R
- HP2: 100 nF, R1=R2≈13.31 kΩ, Q≈1.363, K≈2.266. E96 candidate: 13.3 kΩ, Rg=10 kΩ, Rf=12.7 kΩ.
- HP1: same 1 µF / 2.26 kΩ provisional 70 Hz section.
- LP4: 2.2 nF and R≈9.986 kΩ gives approximately 7.245 kHz. E96 candidate 10.0 kΩ. Two sections use the same Butterworth Q values and gains as CAB-F1.

## Gain and headroom warning

These Sallen-Key candidates are non-inverting and have gain above unity. The HP2 plus LP4 stages alone yield approximately:
- Twin: 2.231 × 1.152 × 2.235 = 5.74 (15.2 dB).
- Bassman: 2.266 × 1.152 × 2.235 = 5.83 (15.3 dB).

The presence section adds up to about +12 dB near its fitted peak. The total gain budget therefore cannot be ignored. A fixed input pad, stage attenuation or a unity-passband active topology may be required. Do not connect this chain directly to an assumed line level until the maximum input and output level are declared and every internal node is checked in both supply modes.

The 70 Hz HP1 fit hit the optimization boundary; widen the fitting range before locking that value. The presence peak also reached the +12 dB optimization limit. The current component mapping covers only HP2 and LP4; it does not yet synthesize the low-mid or presence contours.

## Next circuit gate

1. Build one loaded Sallen-Key HP2/LP4 testbench per profile with the E96 candidate values and realistic op-amp macromodels.
2. Add the HP1 and two broad contour sections, then optimize the loaded cascade rather than multiplying ideal section curves.
3. Check all internal node peaks with a declared +4 dBu maximum input as a provisional stress case; do not assume this level is the final rack contract.
4. Evaluate a unity-passband MFB alternative if the Sallen-Key gain budget leaves inadequate single-supply headroom.
5. Run 1% resistor / 5% capacitor corners and both +12 V single-supply and ±12 V modes before approving the topology.


## ngspice result

The rounded HP1/HP2/LP4 candidates now pass the ideal-op-amp section-level ngspice test. See [CAB_FILTER_RC_CANDIDATE_SPICE_RESULTS_R0.1.md](CAB_FILTER_RC_CANDIDATE_SPICE_RESULTS_R0.1.md). This does not include the low-mid/presence sections or real op-amp limits.
