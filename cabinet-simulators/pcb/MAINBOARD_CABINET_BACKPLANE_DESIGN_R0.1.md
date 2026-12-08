# MAINBOARD PCB — cabinet-card backplane and selector interface R0.1

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Status: preliminary PCB design definition; not a released schematic, routed PCB or fabrication package.

## 1. Scope

MAINBOARD is the first central board for the cabinet-simulator subsystem. It combines:
- four physical dual-simulation card positions, each with a 2×8 interface;
- distribution of the common ±12 V rails;
- the central high-impedance input buffer;
- the interface to the front-panel 1P8T break-before-make output-only cabinet selector (R0.2);
- the selected output connection to the system OUTPUT jack.

Each physical card contains two independent simulation circuits. The first populated CAB-FENDER card implements Twin 2×12 and Bassman 4×10, but these model names are local to that card and are not global slot identities. Four physical cards provide eight independent simulations.

## 2. PSU connection — fixed screw-terminal interface

MAINBOARD receives power from the separate PSU PCB through one 3-position THT screw terminal. Use nominal 5.08 mm pitch as a provisional CAD datum:

| Position | Net | Function |
|---:|---|---|
| 1 | +12V | Positive analogue rail |
| 2 | PWR_0V | Supply midpoint / power return |
| 3 | -12V | Negative analogue rail |

The PSU PCB output terminal must use exactly the same order. Silkscreen all three names beside the terminal on MAINBOARD. Provide test points adjacent to the power-entry region. The terminal must be mechanically supported by the PCB and must accept the selected wire gauge; final current rating and exact TME order code remain subject to load and procurement checks.

Do not use the screw terminal to carry AGND as a fourth connection. AGND is a separate low-level audio-reference conductor in the card interface and system signal-ground architecture.

## 3. Cabinet-card interfaces

Provide four replaceable **HONGQIWEI 805 16P card-edge socket interfaces**, 3.96 mm contact pitch, one per cabinet-card slot. The 16P convention is eight contact positions on one PCB face plus eight opposing positions on the other PCB face; it is not a 2×8 header on one face. The selected logical mapping uses one active face and leaves the opposing face NC.

Active-face functional order:
1. +12V
2. -12V
3. PWR_0V
4. SIM_A_IN
5. SIM_A_OUT
6. SIM_B_IN
7. SIM_B_OUT
8. AGND

The opposing eight contact positions are NC. Do not assume opposing spring contacts are internally common. Exact manufacturer pin numbering, selected face/orientation, accepted card thickness, pad width/length, bevel and socket tail geometry remain OPEN pending the actual connector drawing or sample. Keep the 805 interface as a replaceable mechanical block; do not move or modify the R0.7 filter network to accommodate connector changes. The earlier generic 2×8 / 2.54 mm header datum is superseded and is not the final connector footprint.

The cabinet card retains its own configurable R68 0 Ω link between PWR_0V and AGND as documented in the card placement/ground plan. MAINBOARD must not add another automatic AGND↔PWR_0V bond. The final system bond location must be resolved from the PSU, MAINBOARD, card, jack-sleeve, shield and chassis paths before harness assembly.

## 4. Selector and audio path — R0.2 approved topology

Use one front-panel 1-pole, 8-throw (1P8T), break-before-make/non-shorting rotary selector. It selects only among the eight cabinet-module outputs.

- U6 BUFFER_OUT is distributed in parallel to both inputs on all four cabinet-card slots: TWIN_IN and BASSMAN_IN. All eight logical cabinet modules receive the same buffered audio signal simultaneously.
- Each card has two independent signal paths: pin 4 SIM_A_IN, pin 5 SIM_A_OUT, pin 6 SIM_B_IN, pin 7 SIM_B_OUT. Both input contacts receive CAB_INPUT; outputs remain separate.
- Each of the eight module outputs remains a distinct net and connects to one selector throw.
- The 1P8T common connects directly to the MAINBOARD 2 audio input. MAINBOARD 2 contains microphone processing/selection and the final output driver/jack. No audio signal returns to MAINBOARD 1.
- Keep the validated 680 Ω series output isolator on each cabinet circuit exactly where it is in R0.7.
- The switch must be non-shorting/break-before-make so two module outputs are never momentarily paralleled.
- AGND is a common signal reference and is not switched. +12V, PWR_0V and -12V go directly to every slot through the card-edge connectors, not through the selector.
- J_SEL is a nine-contact external selector harness: pads 1–8 are throws in card order (SIM_A then SIM_B for each card); pad 9 is CAB_SELECTED common and goes directly to MAINBOARD 2. MAINBOARD 1 has no microphone-output return or system OUTPUT connector. Confirm the physical switch-lug numbering from the manufacturer's drawing before harness wiring.
- The existing card input networks present an estimated four-card parallel load of approximately 4.03 kΩ at 1 kHz. This is a first-order estimate; TLE2071AIP loaded stability, output swing, noise and distortion checks remain open. See MAINBOARD_4SLOT_SELECTOR_NETMAP_R0.1.md.

This R0.2 section supersedes the earlier R0.1 2P8T arrangement that switched both input and output. Do not use the historical two-pole selector map for wiring or fabrication.

## 5. Input buffer

Retain the defined central input buffer:
- U6: TLE2071AIP, DIP-8, THT socket;
- unity-gain non-inverting follower;
- R1: 1.00 MΩ THT input impedance from input signal to AGND;
- U6 pin 6 directly connected to pin 2; input signal to pin 3;
- pin 7 = +12V, pin 4 = -12V; pins 1, 5 and 8 NC;
- local 100 nF bypass from +12V to PWR_0V and from PWR_0V to -12V close to U6;
- local 10 µF bulk capacitor per rail at the board power-entry area.

The input buffer is a new system-level stage and still requires real-device input headroom, noise, stability, source-impedance and cable-capacitance validation. Do not alter the cabinet R0.7 networks to compensate for it.

## 6. Power distribution and grounding

- Distribute +12V, PWR_0V and -12V from the screw-terminal entry to the four card slots using copper sized for the total simultaneous load and connector ratings.
- Keep power-return paths and local decoupling currents out of the AGND signal spine.
- Route AGND as a distinct low-level signal-reference conductor to each card interface.
- Do not pour or merge AGND and PWR_0V as one plane.
- No second system-level AGND↔PWR_0V bond is to be introduced on MAINBOARD unless a complete grounding review explicitly assigns the star point here and the configurable card links are treated accordingly.
- Place power test points at entry and, where practical, at the farthest card slot to measure distribution drop.
- Local decoupling at the five TLE2074AIN packages remains on the cabinet card; MAINBOARD's U6 receives its own local decoupling.

## 7. Mechanical and fabrication approach

- THT terminals, DIP sockets and serviceable components wherever practical.
- Preserve the existing four-slot mechanical concept and card insertion/retention datum.
- For the long 58 mm-wide daughtercard (current zoned candidate length 175 mm), use the existing lower 805 edge socket as the lower locating point and a simple approximately 30 mm-wide upper retaining flat/bar opposite it. No additional printed guide rails or new chassis penetrations are planned. This assumes rack installation, no routine internal cable handling, and all user-operated rotary controls/switches mounted to the enclosure rather than the plug-in cards. Keep the clamp clear of components, solder joints and copper; distribute pressure across the board edge rather than point-loading the laminate. Verify retention by a 1:1 mechanical mock-up before final fabrication.
- Keep the four HONGQIWEI 805 16P socket footprints replaceable and provisional until exact pin numbering, card thickness, edge-pad geometry, tail positions and mounting-hole dimensions are verified.
- Board outline, mounting-hole positions, selector harness connector, jack connectors, terminal-block order codes and card-socket footprints remain open pending chassis measurements and connector selection.
- Use conservative home-etch clearances only after the actual copper process and board fabrication method are established.
- No unverified plated vias or hidden second copper layer may be assumed in a single-sided home-etched design.

## 8. Required verification before fabrication

- Schematic ERC and package pin-number audit against TI datasheets.
- Selector contact map and break-before-make verification.
- Input-buffer stability/noise/headroom and 1 MΩ input-impedance check.
- Power distribution current, copper width, screw-terminal rating and far-slot voltage-drop check.
- AGND/PWR_0V continuity and single-point bond audit across the complete system.
- Card connector mechanical fit, pin numbering and insertion/removal check.
- PCB DRC, jumper list (if single-sided), 1:1 print scale, drill drawing and toner-transfer artwork review.

## 9. Release boundary

This document fixes the MAINBOARD functional partition and the PSU screw-terminal interface. It does not claim a routed PCB, completed native KiCad schematic, ERC/DRC pass or fabrication-ready artwork. The validated Twin/Bassman R0.7 networks and component values remain unchanged.


## 7.1 Front-panel clearance for every installed daughtercard — binding system constraint (2026-12-08)

- The front-panel plane is a hard mechanical keep-out boundary. With a daughtercard fully seated in its MAINBOARD edge socket, **no part of the daughtercard may project forward beyond the inner face of the front panel**. This applies to the CAB-FENDER Twin/Bassman card and every microphone/other daughtercard using the same card-bank architecture.
- Check the complete installed envelope, not only the bare PCB outline: component bodies, sockets, trim controls, solder joints, connector bodies, card-edge overhang, retention features and manufacturing tolerances all count.
- The 58 × 175 mm CAB-FENDER card envelope is retained as the current two-module card geometry. Do not shorten or resize it merely to solve a front-panel collision. First establish the actual seated card position from the edge-socket mating datum and compare the card's forwardmost point with the front-panel inner plane.
- If the seated card would enter the front-panel volume, move/reposition the MAINBOARD and its socket bank rearward (or revise the chassis/backplane placement) by the measured interference plus a practical assembly tolerance. Preserve the required socket alignment, card insertion path, rear wiring bend radius, selector clearance and mounting support when doing so.
- Apply the same datum and clearance check to the future microphone card before freezing its outline. A shorter microphone PCB is acceptable only if its seated envelope and retention land remain compatible; it must not protrude forward either.
- Do not freeze MAINBOARD's final outline or its front-to-back chassis position until the front-panel inner plane, panel thickness/returns, socket seating datum, fully mated card position and maximum component envelope are represented in one dimensioned horizontal plan/section. The current 100 × 140 mm MAINBOARD outline is still provisional and may be shifted/reworked to satisfy this rule.
- Required release check: a 1:1 mechanical stack-up or CAD assembly must show positive clearance between the entire installed card envelope and the front-panel inner plane, including tolerance. A flush/touching fit is not accepted.


## 7.2 Common daughtercard edge datum and shared retainer — binding system rule (2026-12-08)

All plug-in card sockets on MAINBOARD shall share one straight connector line, common orientation and common fully-mated seating datum. Every daughtercard (CAB-FENDER, microphone, speaker, output, selector, power-interface and future cards) shall begin its edge-contact region at the same defined coordinate relative to its front-facing end. No card may introduce a card-specific connector setback or projection. The common system contract is `COMMON_DAUGHTERCARD_EDGE_DATUM_AND_RETENTION_STANDARD_R0.1.md`.

Provide one continuous removable top retaining flat/bar across the full card-bank width. It is a withdrawal stop, not a clamp: use broad/smooth or compliant retention lands and a controlled stop so it prevents upward card movement without bending PCBs or contacting components, solder joints or copper. All cards insert downward and extract upward with the front panel installed; power is disconnected before service.

Define a common front-panel inner reference plane F0 and card-front datum C0. Every fully seated card's complete envelope must remain behind F0 with positive tolerance clearance. The final numeric setback, retainer height, pad thickness and socket-line coordinate remain open pending actual chassis and connector dimensions. Do not freeze mechanical geometry or claim fabrication readiness until one coordinated 1:1 assembly drawing verifies every card and the continuous retainer.


## 10. Superseding system-level selector and board-boundary clarification — 2026-12-08

The model-specific Twin/Bassman names above are historical labels for the first CAB-FENDER card only. The MAINBOARD 1 interface is generic: four physical cards, two independent simulations per card, eight outputs total. Use SIM_A/SIM_B and SLOTn_SIM_A_OUT/SLOTn_SIM_B_OUT in the backplane netlist and selector harness. The 1P8T common CAB_SELECTED goes one way to MAINBOARD 2. Microphone processing, final output driver and system OUTPUT jack belong to MAINBOARD 2; no audio return is routed to MAINBOARD 1. The newer R0.2 selector net map and MAINBOARD_1_TO_MAINBOARD_2_INTERFACE_R0.1.md supersede any older OUTPUT-common wording in this preliminary document.
