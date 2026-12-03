# AB763 C-FD source register

## Governing primary sources

### S-001 — Fender factory Twin Reverb AB763 schematic

- Title: Fender “Twin Reverb-Amp AB763” Schematic Notice
- Drawing: C-FD
- URL: https://img1.wsimg.com/blobby/go/1ea1afec-65fc-4884-8a57-feba2037cbeb/downloads/Fender-Twin-Reverb-AB763-Schematic.pdf
- Relevant content: complete factory circuit schematic (PDF page 1) and matching chassis/wiring layout (PDF page 2).
- Confirmed identity: Twin Reverb-Amp AB763; four 6L6GC output tubes; 12AT7/12AX7/7025 tube stages; output transformer and speaker system; factory reverb and optical vibrato branches.
- Printed drawing notes: voltages measured to ground with electronic voltmeter; values ±20%; resistors 1/2 W, 10% unless noted; capacitors at least 400 V unless noted.
- Use: governing authority for circuit topology, component values and factory connection endpoints.
- Visual inspection completed against the full-page schematic image (PDF page 1): two 70 µF / 350 V reservoir sections, two 220 kΩ / 1 W balancing resistors, three 20 µF / 525 V downstream filter sections at B/C/D, and six silicon rectifier diodes in two three-diode strings.
- Status: registered and visually cross-checked; detailed pin-to-pin transcription remains in progress.

### S-002 — Matching Fender factory Twin Reverb AB763 layout

- Same C-FD drawing set, matching layout sheet.
- URL: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf
- Use: tube/socket and control placement, physical wiring, transformer lead colours, heater harness and control layout.
- Confirmed Vibrato controls: Bass 250 kΩ-A, Middle 10 kΩ-A, Treble 250 kΩ-A, Volume 1 MΩ-A and Bright switch.
- Layout note: resistors 1/2 W, 10% unless noted; capacitors at least 400 V unless noted.
- Status: registered; physical layout is not a substitute for electrical endpoint/pin numbering.

### S-003 — Fender '65 Twin Reverb Owner's Manual, P/N 037969

- URL: https://wiki.newadelphi.uk/wiki/images/5/5b/Fender65TwinReverbManual.pdf
- Relevant pages: 2–3 (circuit identity, input impedance/sensitivity and channel behaviour); p. 5 (rated physical output).
- Recorded reference facts: Input 1 = 1 MΩ; Input 2 = 136 kΩ; Input 1 has 6 dB more gain; 85 W RMS minimum into 4 Ω and 4 Ω output impedance.
- Use: functional and external-interface cross-check; does not overrule factory schematic component connections.
- Status: secondary factory documentation registered.

## Secondary cross-checks

### S-010 — Circuit Codex AB763 Twin reconstruction

- URL: https://circuitcodex.com/amps/ab763-twin/
- Use: independent transcription cross-check and CC0 tube-model provenance.
- Limitation: secondary reconstruction; its own modelling scope/limitations do not override the Fender C-FD drawing.
- Status: cross-check only.

### S-011 — Rob Robinette AB763 references

- URLs:
  - https://robrobinette.com/images/Guitar/AB763_Models/AB763_Twin_Reverb_Layout_DIYLC.pdf
  - https://robrobinette.com/AB763_Model_Differences.htm
- Use: secondary topology/layout cross-check only.
- Status: cross-check only.

## Model source records

### M-001 — Circuit Codex 12AX7, 12AT7 and 6L6GC models

- Upstream: https://github.com/TheAnalogMaker/circuit-codex/tree/main/models
- License stated by upstream: CC0 1.0 Universal.
- Method: Koren-form models fitted by Circuit Codex to published tube datasheet anchor points.
- Known limitations: no heater model; no grid-current model; anchor-point fits; transient deep-clipping and screen-current accuracy away from anchor points are approximate.
- Status: provenance is documented in legacy source README; re-verify upstream license and pin order before copying any file into this public repository. Not yet qualified for the Twin operating range.

### M-002 — Hammond 1750W output transformer candidate

- Product: Hammond 1750W, discussed as a practical replacement-equivalent for Fender 125A29A.
- Status: candidate only; not the original Fender transformer and not a validated full electromagnetic model.
- Legacy model limitations: linear approximation; core nonlinearity/hysteresis and several parasitic effects are not fully represented.
- Rule: compare transformer behaviour in the complete amplifier context; do not reject the physical part solely because a simplified SPICE model is incomplete.

### M-003 — Hammond 290FEX power transformer candidate

- Product: Hammond 290FEX replacement candidate used in legacy PSU work.
- Status: candidate only; not the original factory TR1. Its winding/tap details differ from factory-source assumptions and must be assessed as a practical replacement.
- Rule: do not substitute its parameters into the factory-reference model without a separately labelled replacement scenario.

## Source hierarchy

1. Fender C-FD factory schematic for electrical topology and component endpoints.
2. Matching Fender C-FD layout for physical wiring/socket/control context.
3. Fender '65 Twin manual for operating/interface reference data.
4. Secondary transcriptions for independent error detection only.
5. SPICE models as computational approximations, never as authority over the source circuit.

When sources disagree, preserve the conflict in the source register and resolve it before schematic freeze. Never silently import values from a Deluxe Reverb, Vibroverb or another AB763-family amplifier.


### M-004 — Tube socket basing reference

- 7025/12AX7 and 12AT7: RCA basing 9A / B9A, with pins 1–3 and 6–8 as the two triode sections and pins 4/5/9 for the heater.
- 6L6GC: RCA basing 7AC, with pin 3 plate, pin 4 screen, pin 5 control grid, pins 2/7 heater and pin 8 cathode/beam structure.
- Sources: RCA 12AT7 data sheet (1954), RCA 12AX7 basing cross-check, and RCA 6L6-GC data sheet (1960); URLs are listed in `circuits/reference/AB763_TUBE_SOCKET_PINOUTS_R0.1.md`.
- Use: physical pin numbering only. Does not determine which tube socket or triode section performs each stage in the Twin; those assignments must be correlated to C-FD layout and schematic.
- Status: generic basing cross-checked; per-socket circuit assignment remains OPEN.

- Independent Twin AB763 input-network and stage transcription cross-check (secondary, not governing): https://bench.swellamps.com/preamp-reverb-twin-1963/ — used to cross-check the two 68 kΩ input paths, Input 1 1 MΩ jack-side leak, and the 34 kΩ / 136 kΩ jack-loading behaviour. Factory C-FD remains authoritative for exact wiring and lug mapping.


### S-012 — CTS 450G potentiometer taper reference

- Datasheet: https://www.ctscorp.com/Files/DataSheets/Potentiometers/Potentiometer-450G-datasheet.pdf
- Relevant specification: audio taper (A); nominal 10% electrical resistance at 50% shaft rotation; resistance tolerance ±20% (see the specific ordering table).
- Use: representative taper curve for the R0.7 250 kΩ-A tone/volume controls. It supports the electrical split used for the nominal 50%-shaft setting; it does not prove that Fender fitted this exact CTS series, manufacturer or production lot.
- Status: secondary manufacturer reference; factory C-FD value/taper marking remains governing.

### S-013 — Jensen C12N loudspeaker specification

- Product page: https://www.jensentone.com/vintage-alnico/c12n
- Relevant nominal parameters used for the proxy: Re 6.05 Ω, Le 0.9 mH, Fs 113 Hz, Qes 0.92, Qms 2.6, Qts 0.68.
- Use: one documented 8 Ω C12N-derived driver proxy; two identical drivers are connected in parallel for a nominal 4 Ω cabinet load.
- Limitations: the factory C-FD drawing does not identify a unique fitted speaker. The proxy is not a claim that every Twin shipped with C12N drivers; no Le production tolerance interval is inferred where the source does not publish one.
- Status: manufacturer specification used as a bounded nominal proxy, not factory fitment proof.
