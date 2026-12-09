# LS-Cab R1.2 — schematic audit findings from source image

Source: user-provided LS-Cab Build Doc (EN), page 2. The 1200 dpi schematic image was inspected at full resolution.

## Definitive corrections to the R1.0 deck

R1.0 is not merely missing a tolerance sweep; its topology is materially wrong. Examples:

- The 500 kΩ trimmer R2 is wired as a voltage divider from IN to GND, with its wiper feeding C2 (10 nF). It is not a series 250 kΩ + 250 kΩ split with the wiper represented as the signal node at a fixed 50% position.
- A1.1 is an inverting active filter stage: its non-inverting input is at 1/2U, while its inverting input is the junction of R5 (240 kΩ), R7 (20 kΩ), and C7 (4.7 nF). R1.0 instead connected the non-inverting input to VREF and invented a different feedback network.
- The A1.1 feedback/filter ladder is R7 (20 kΩ), R10 (36 kΩ), C7/C8/C11/C13 (4.7 nF each), with shunts R8 (6.8 kΩ) and R12 (820 Ω). R1.0 did not preserve the exact ladder junctions.
- A1.2 has a non-inverting input fed from A1.1 through R14 (18 kΩ) and R18 (20 kΩ), with C16 (2.2 nF) shunting their junction. Its inverting feedback network includes C21, R21/R22/C22, and R23/R26/C24/R25/R27/R28. R1.0's A1.2 topology was fabricated and is not acceptable.
- A2.1 is a non-inverting active stage with its own C23/R25/C28 input network and R23/R26/R27/C24/R28 feedback/bias network. It is not a simple generic follower as assumed in R1.0.
- A2.2 is a voltage follower (pin 6 tied to pin 7) with the R1/R3/R4/R6/C1/C5/C9 input network.
- A3.1 is a voltage follower (pin 2 tied to pin 1); the R13/R16/R19/R20/C14/C18/C20/C27 network around it is not the R1.0 invented topology.
- A3.2 is a voltage follower (pin 6 tied to pin 7), followed by C31 (1 µF), R30 (100 kΩ) and R31 (1 kΩ) output network.

## Consequence

The R1.0 simulated frequency response and all conclusions based on it are invalid as measurements of the published LS-Cab circuit. Do not compare it quantitatively with the author's graph. The old report must be treated as a record of a failed prototype netlist only.

## BOM count audit (source list)

Resistors: 27 pieces total, including four 20 kΩ, four 22 kΩ, three 36 kΩ and two 24 kΩ? Note: the source list counts are to be independently script-checked against the finished netlist before release.
Capacitors: 25 pieces total by listed quantities; use the PDF's exact dielectric categories and ratings.
Semiconductors: 3 × TL072 DIP-8.
Trimmer: 1 × 3362P 500 kΩ.

## Gate status
- Schematic visual audit: completed for stage topology and major junctions.
- Pin-by-pin netlist transcription: still required.
- BOM-to-netlist automated count: not yet passed.
- DC operating point: not yet run on a valid complete netlist.
- AC and Monte Carlo: blocked until pin-by-pin netlist audit passes.

The user-approved ±1% metal-film resistor tolerance remains the nominal tolerance envelope for later calculations. Do not use the prior R1.0 numerical table as circuit data.
