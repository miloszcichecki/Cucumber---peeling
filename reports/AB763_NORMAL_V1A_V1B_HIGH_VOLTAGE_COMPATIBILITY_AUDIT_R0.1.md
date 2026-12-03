# Physical Normal V1A/V1B high-voltage compatibility audit — R0.1

**Date:** 2026-12-03  
**Branch:** `main`  
**Disposition:** BLOCKED FOR DIRECT CONNECTION — isolated low-voltage cell PASS is retained as a characterization result only.

## Why this audit was required

The two C1 physical load cells were validated as isolated circuits with a 15 V plate-feed source. The accepted full-connected factory M-034 operating point is not a 15 V environment.

The archived M-034 baseline log from accepted run [47122762275](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47122762275) gives:

| Node | Factory baseline DC |
|---|---:|
| Rail D | 409.013943 V |
| PN1 (V1A plate) | 270.549640 V |
| KN1 (V1A cathode) | 2.076965 V |
| PN2 (V1B plate) | 276.549742 V |
| KA (shared V1B/V2B cathode) | 2.172413 V |

The existing C1 physical transistor is Central Semiconductor 2N5088. Its official maximum VCEO is 30 V; the 2N5088 model/test circuit only demonstrated operation with approximately 11.5 V VCE. Directly connecting its collector to PN1/PN2 in the original high-voltage reference would grossly exceed the 30 V rating. The 15 V isolated tests cannot qualify that connection.

## What remains valid

- V1A isolated low-voltage fixture: current 1.383072 mA; |Z| 56.9691/56.9644/56.7874 kΩ at 100 Hz/1 kHz/10 kHz; phase and local VCE gates passed.
- V1B isolated low-voltage fixture: current 1.328539 mA; |Z| 58.1379/58.1331/57.9449 kΩ at 100 Hz/1 kHz/10 kHz; phase and local VCE gates passed.
- These results remain useful as low-voltage transistor-cell characterizations. They are **not** evidence of high-voltage compatibility, production readiness, or successful connected integration.

## Engineering decision

Do not connect either C1 cell directly to PN1/PN2 in the 409 V factory reference. Do not mark the connected Normal load integration PASS.

The next design must provide a physically safe high-voltage interface. Evaluate a cascode/load-stack approach in which:
- A high-voltage device handles the plate-node voltage.
- The existing 2N5088 low-voltage current-setting device is held within its own VCEO limit.
- The actual PN1/PN2 DC currents and incremental port impedances remain matched to M-030.
- The physical 47 nF / 220 kΩ Normal MIX branch, original tone stack/pot network, KN1 1.5 kΩ / 25 µF, and shared KA 820 Ω / 25 µF remain intact.
- The shared KA current is ultimately supplied by the actual V2B stage, not by a fixture source in the production circuit.

Diodes Incorporated DSSHV8560E is a **research candidate only** for a high-voltage cascode device: the official datasheet specifies 600 V VCEO, 0.5 A collector current, SOT223 and power dissipation up to 2 W under stated board conditions. The official datasheet does include a DC safe-operating-area curve. A first visual read suggests the nominal 1.32–1.38 mA operating points near 257–263 V lie inside that curve, but the margin must be digitized/checked against worst-case voltage/current and temperature derating. Thermal conditions on the intended PCB, model availability/quality and actual cascode bias must also be checked before selection. No part is accepted by this note.

## Required next tests

1. Obtain/validate a suitable high-voltage transistor model or construct a transparent datasheet-bounded model with explicit limitations.
2. Design a cascode bias that holds the 2N5088 collector below a conservative VCE limit over startup, signal swing and all relevant corners.
3. Check high-voltage device VCE peak, power, junction temperature, linear SOA, leakage, base drive and dissipation at the M-030 currents.
4. Simulate the complete connected Normal loading with the original plate resistors and 409 V rail. Use the actual 100 kΩ plate feeds, not the 15 V/100 kH isolated fixture feeds.
5. Compare the connected MIX magnitude/phase and DC nodes with accepted M-030/M-034 data. Only then close the integration gate.

## References

- M-034 baseline artifact and log: run 47122762275, artifact 15729138129.
- Central 2N5088 datasheet: VCEO = 30 V (Central Semiconductor official datasheet).
- Diodes DSSHV8560E official datasheet: 600 V VCEO; SOT223; 2 W maximum under specified copper-board conditions. Candidate status only.
