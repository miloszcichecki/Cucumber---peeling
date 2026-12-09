# BAJA CV30M1960A — Restore R0.4 / Bajaman change audit

Date: 2026-12-09
Base: `restore/baja-master-20261209-1608`
Scope: preserve Bajaman's author-confirmed CV30M1960A implementation, not a literal Rev.1 transcription.

## Primary source
Freestompboxes thread: https://www.freestompboxes.org/viewtopic.php?t=28982
Relevant author posts: 7 Apr 2018 11:23; 7 Apr 2018 21:27; 8 Apr 2018 10:57; 9 Apr 2018 01:17; 9 Apr 2018 05:48; 9 Apr 2018 10:30; 10 Apr 2018 22:00; 11 Apr 2018 20:56.

## Accepted author-confirmed implementation details

1. **Input 1M5 resistor omitted.** Bajaman explicitly confirms it is not present in his pedal or corrected Vero layout. It only suppresses DC switching pulses; because the input capacitor is grounded in bypass, omitting it has no effect on frequency or phase response.
2. **Mid-notch resistor = 5k6, not 6k8.** This is the resistor connected to the pair of 33 nF capacitors. Bajaman calls 6k8 an error on the earlier Vero drawing. The 6k8 version causes about +0.75 dB extra mid boost around 1 kHz.
3. **Blue status LED series resistor = 33k, not 1k5.** Explicitly confirmed for the prototype.
4. **S2 PRE OUT connection:** corrected Vero routing connects it to row G. Bajaman reconfirmed this on 11 Apr 2018 after a forum user noticed the PRE OUT trace was otherwise unconnected in the earlier drawing; the corrected layout was reposted.
5. **Tube-driven output level trim:** the output section was lowered using a divider made from two 4k7 resistors, to match PRE OUT and avoid clipping following filter stages.
6. **Op-amp choice:** Bajaman's actual build used four OPA2134 dual op-amps because that was what he had available. He explicitly says TL072, NE5532 and LM833 also work; TL062 is another low-current option. These are alternatives, not additional parallel devices. PCB footprint should support a socketed DIP-8 dual op-amp.
7. **Supply headroom note:** Bajaman states a higher supply rail is beneficial, giving 18 V up to 30 V as a range. Treat this as an author design recommendation to be checked against the complete power/signal schematic and device ratings before choosing the final supply; do not silently replace the documented supply.
8. **Schematic typo:** Bajaman says the schematic typo was corrected in his 7 Apr 2018 post. The corrected schematic attachment is the reference over the earlier typo.

## Source-image cross-check performed for R0.4

- The two Vero layout PNGs present in the earlier supplied set were 640×577 and pixel-identical; they represent the same early layout image, not independent revisions.
- The early Vero cuts image (480×640) is superseded. On 6 Oct 2018 Bajaman explicitly reposted the corrected Vero layout and corrected cuts after discovering that the earlier mirrored cuts image had omitted/mis-mirrored the bottom six rows. The October 2018 corrected pair is the authoritative physical stripboard reference. Do not treat the early cuts image as valid for PCB conversion.
- The prototype gutshot is 369×640 and shows the physical perfboard build; Bajaman states the gutshot differs in physical layout from the Vero but is electronically the same.
- The supplied schematic GIF is 3934×1076. It shows the 1M5 input resistor and 1k5/orange LED as historical drawing values, while Bajaman later confirms the final build omits 1M5 and uses blue LED + 33k. The 5k6 mid-notch value is separate from the other 6k8 resistor in the 22n filter network; do not globally replace every 6k8.
- Important limitation: the October 2018 corrected layout/cuts attachments are visible in the forum thread text, but their image files have not yet been imported into this repository branch. The early 640×577 layout and early 480×640 cuts in the source bundle are not a substitute for those corrected attachments.
- The supplied partial drawing independently confirms the 25k control detail and the corrected 33n / 5k6 / 33n network.

## Additional author-confirmed design data

- On 8 Apr 2018 10:57, Bajaman specifies two cascaded Sallen-Key low-pass filters, slightly underdamped; the second is modified to add a small mid peak around 1 kHz.
- Per filter: fc = 5616.651827034 Hz; Q = 1.4398509407947; damping ratio ζ = 0.34725816807401.
- He expects approximately +3 dB peaking around cutoff from one section, up to +6 dB for both in series, and states the total should not exceed +9 dB. He explicitly disputes an external measurement showing +15 dB at just over 5 kHz.
- On 9 Apr 2018 10:30, he confirms simulations used TL072 while the actual pedal used 4 × OPA2134; he doubts the op-amp difference explains the measurement discrepancy and suggests checking the breadboard against the Vero layout.
- On 9 Apr 2018 01:17 and 05:48 he posted measured response plots of the actual pedal, identifying black as PRE OUT and blue as power-tube-driven output. The plots are source evidence, not a component-value change.

## Circuit behaviour documented by the author

- Two Sallen-Key, slightly underdamped low-pass filters are cascaded; the second is modified to add a small mid peak around 1 kHz.
- Each low-pass section: fc = 5616.651827034 Hz; Q = 1.4398509407947; damping ratio = 0.34725816807401.
- Bajaman states that the tube-driven output level was reduced to match the preamp output and prevent clipping the filter stages.
- His actual pedal frequency-response plots were reported as agreeing with simulation.

## Do not misclassify as confirmed CV30M1960A modifications

- Suggested Greenback conversion values (270 nF to 220 nF near IC2a; 27 kΩ to 18 kΩ near IC4b) were proposed by another forum participant and explicitly cautioned as originating from a different, non-identical earlier design. Do not apply to the CV30M1960A.
- Other users' measurement plots, suspected 5 kHz peaks, and capacitor-brand/value speculation are not author-approved circuit changes.
- OPA2134 is the actual prototype part, but TL072 / NE5532 / LM833 / TL062 are author-approved alternatives; do not treat them as required simultaneous changes.
- Higher rails are an author recommendation, not authorization to exceed any component's voltage rating.

## PCB implementation gates

- **Revision correction (6 Oct 2018):** the final Vero cuts image was corrected by Bajaman after he identified a mirroring error affecting the bottom six rows. This supersedes any earlier assertion that the early cuts image is final. Forum confirmation: https://www.freestompboxes.org/viewtopic.php?start=20&t=28982

- Transcribe the corrected author schematic to a complete pin-level netlist first.
- Resolve schematic versus corrected Vero versus prototype gutshot discrepancies. The gutshot may differ in physical layout but Bajaman states it is electronically the same.
- Preserve the corrected Vero as a cross-check; do not copy stripboard copper as though it were a conventional PCB netlist.
- Build a new single-sided, THT KiCad schematic and routed PCB with DIP-8 sockets.
- Verify phantom-power exposure on balanced XLR output components; electrolytic voltage ratings must be suitable for possible 48 V phantom power.
- Run ERC, DRC, netlist equivalence, polarity/connector checks, and 1:1 mirrored print-scale validation before fabrication release.

## Current release status

R0.4 is a source-audit/restore checkpoint only. It does not claim that a finished, electrically validated KiCad schematic, routed PCB, Gerbers, or production PDFs exist. No fabrication release is authorized by this audit alone.
