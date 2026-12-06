# PCB guidelines — 60 × 90 mm thermotransfer cards

**Status:** layout rules for the first prototype; not a routed design  
**Manufacturing preference:** THT passives/connectors, single-sided copper where practical; two-sided only where routing and ground integrity justify it.

## 1. Mechanical outline and placement

- Nominal finished board outline: 60.0 × 90.0 mm. Add board-edge and mounting-hole dimensions only after rack card guides, standoffs and connector positions are measured.
- Reserve a consistent connector edge and a repeatable pinout across cards.
- Put signal input and output connectors at opposite ends where possible to reduce feedthrough.
- Put controls/trimmers on the front-accessible edge only if the chassis/front-panel geometry supports adjustment after installation.
- Keep the ribbon Mic Sim input/high-impedance nodes away from power connectors, TL074 output traces, transformer wiring and board edges.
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

## 7. Mains safety boundary

Do not etch or hand-solder exposed 230 V mains circuitry as part of these signal cards. Mains input, fuse, switch, inlet, strain relief and primary wiring belong in a mechanically protected and insulated assembly, designed and verified to applicable standards. If a custom mains PCB is ever proposed, it requires a separate professional creepage/clearance, material, enclosure, fuse and compliance review.
