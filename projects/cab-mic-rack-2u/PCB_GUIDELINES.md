# PCB guidelines — 60 × 90 mm thermotransfer cards

**Status:** layout rules for the first prototype; not a routed design  
**Manufacturing requirement:** every 60 × 90 mm PCB, including the low-voltage PSU card, must be feasible for home thermotransfer. Prefer THT passives/connectors and single-sided copper. Two-sided boards are allowed only if all vias can be made as soldered wire rivets/jumpers and the artwork remains reproducible by the user's process.

## 1. Mechanical outline and placement

- Nominal finished board outline: 60.0 × 90.0 mm. Add board-edge and mounting-hole dimensions only after rack card guides, standoffs and connector positions are measured.
- Reserve a consistent connector edge and a repeatable pinout across cards.
- Put signal input and output connectors at opposite ends where possible to reduce feedthrough.
- Put controls/trimmers on the front-accessible edge only if the chassis/front-panel geometry supports adjustment after installation.
- Keep all high-impedance microphone-bank nodes away from power connectors, active output traces, transformer wiring and board edges. Keep each passive filter's source/load path short and clearly isolated.
- Place each IC's 100 nF bypass capacitor directly adjacent to its supply pins with the shortest possible loop. Add local bulk capacitance near the card power entry.
- Keep mode jumpers clearly marked SINGLE / DUAL and physically inaccessible while powered if practical.

## 2. Thermotransfer trace rules

These are conservative starting values for common home etching/toner-transfer processes; verify the actual process with a coupon before committing:
- ordinary analog signal: 0.4–0.6 mm;
- low-current power distribution: 0.6–1.0 mm;
- higher-current supply/return: calculate from current and copper thickness; start at 1.0–1.5 mm only for modest currents and short runs;
- fine-pitch IC escape: 0.3–0.4 mm only after a successful process coupon;
- preferred minimum clearance: 0.4 mm; absolute prototype target 0.3 mm only where the process coupon proves reliable;
- do not use thermal-relief spokes narrower than the etching process can reproduce;
- avoid acute corners and long parallel runs between input and output.

For mains-voltage conductors, do not use hobby thermotransfer PCB construction. Keep 230 V AC off all signal cards and off the low-voltage PSU PCB unless the board is professionally designed, fabricated and safety-reviewed for mains. The safer R0.1 approach is a separately insulated, fused, mechanically retained mains harness to the transformer primary, with the low-voltage PSU board confined to isolated secondary circuitry.

## 3. Ground and V_REF

- In dual-supply mode, signal reference is 0 V; V_REF is tied to 0 V only where the card architecture requires it.
- In single-supply mode, V_REF is a low-impedance buffered midpoint, nominally +6 V, not a high-impedance resistor-divider node shared by multiple signal stages.
- Treat V_REF as a signal reference/bias rail, not as a substitute for power return or protective earth.
- Use a ground plane or broad return copper where possible. On a single-sided board, use a deliberate star/branch return and avoid routing output currents through the input return.
- Do not connect separate card grounds through potentiometer bodies or mounting screws.
- On a two-sided card, use a continuous 0 V reference plane where practical, with stitching vias at short intervals. Home-made via wires must be mechanically secure and soldered on both sides.
- Keep rectifier charging current and transformer secondary return away from the audio 0 V reference. Join at the PSU's planned star point.

## 4. Power and decoupling

- Use local 100 nF ceramic bypass at every op amp package; add 10–47 µF local bulk as justified by measured load and wiring impedance.
- Check polarity and voltage rating of electrolytics for both modes. In single-supply mode, capacitors may see different DC bias than in dual mode.
- Ensure the TL074 supply pins are wired for the selected mode and that all unused amplifier sections have defined inputs and stable closed-loop configurations.
- Never leave unused TL074 inputs floating. Tie each unused section as a follower or to a defined quiet reference through an appropriate network.
- Add test points for +12 V, 0 V, V_OPA− and V_REF, plus input/output and key filter nodes.

## 5. Thermal-transfer and serviceability

- Prefer DIP-14 TL074 where available, socketed only if socket contact resistance/reliability is acceptable; otherwise soldered DIP with test access.
- Use THT resistors and capacitors, with resistor spacing sufficient for hand rework.
- Keep trimmers accessible and mark initial nominal positions.
- Silkscreen/net labels are useful but optional for home-made boards; add clear copper-side labels or printed assembly sheets.
- Use polarized/keyed connectors and mechanically support heavy cables.

## 6. Test coupons and inspection

Before each batch:
1. etch a coupon with 0.3/0.4/0.5/0.6 mm tracks and clearances;
2. inspect under magnification for pinholes, bridges and under-etch;
3. measure continuity and isolation;
4. check every board for shorts between adjacent IC pads and power rails;
5. tin/protect copper and verify connector mechanical fit;
6. run an unpowered resistance/continuity check before inserting ICs.

## 7. Thermotransfer requirement for the PSU card

The low-voltage PSU PCB must also be suitable for home thermotransfer. Keep the 230 V AC primary side entirely off this PCB: use a separately insulated, fused, strain-relieved chassis wiring assembly to the transformer. The PSU PCB receives only the isolated low-voltage secondary. Use generous trace widths for rectifier/reservoir/regulator current paths, wide clearances, large pads and THT parts. Calculate copper width from measured/design maximum current and copper thickness; the preliminary widths in Section 2 are not a substitute for current/temperature calculation. Do not use fine-pitch SMD packages or hidden plated-through vias that cannot be reproduced at home.

## 8. Card-specific placement and electrical separation

- **CAB-FENDER:** one 60 × 90 mm card with two independent circuits: Twin Reverb 2×12 Jensen C12N and Tweed Bassman 5F6-A 4×10 Jensen P10R. Reserve two distinct placement/routing zones. Each circuit has its own input, complete filter network, feedback path (if active), output and test points. Shared signal/filter components are prohibited; only power and intentionally designed reference/ground distribution may be common.
- **CAB-MARSHALL:** one separate card with two independent Marshall cabinet simulations, subject to the same separation rules.
- **MIC-1 and MIC-2:** each card carries four independent passive microphone-response networks. Together they form one shared bank of eight networks accessible to both MAN-1 and MAN-2. Use one 2-pole, 8-position, break-before-make selector per manipulator: one pole routes the Cab signal to the chosen filter input, the other routes that filter output to the channel input. This activates only the selected network(s). The same network may be selected by both channels simultaneously; validate the combined source loading and the two-input load on its output.
- **MAN-1 and MAN-2:** independent channel controls. Each has its own continuous POSITION control and ON/OFF-AXIS switch, plus its own mic selector. Do not share potentiometer wipers, axis-switch contacts or active filter stages between the two channels.
- The base mechanical row remains eight signal cards plus one separate low-voltage PSU card. Keep microphone cards away from the toroid and mains harness. Place MAN-1 and MAN-2 next to each other as requested, while keeping their signal and supply return paths independent.
- For every card, preserve the 60 mm vertical × 90 mm front-to-back orientation; the PCB plane is perpendicular to the front panel and parallel to the rack side wall.

## 9. Mains safety boundary

Do not etch or hand-solder exposed 230 V mains circuitry as part of these signal cards. Mains input, fuse, switch, inlet, strain relief and primary wiring belong in a mechanically protected and insulated assembly, designed and verified to applicable standards. If a custom mains PCB is ever proposed, it requires a separate professional creepage/clearance, material, enclosure, fuse and compliance review.
