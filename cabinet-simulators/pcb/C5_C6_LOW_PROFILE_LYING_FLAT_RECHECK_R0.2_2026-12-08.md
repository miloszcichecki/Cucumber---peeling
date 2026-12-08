# C5/C6 LOW-PROFILE LYING-FLAT PLACEMENT RECHECK R0.2 — 2026-12-08

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Source PCB: `cabinet-simulators/pcb/MAINBOARD_4SLOT_MOUNTING_CANDIDATE_R0.4.kicad_pcb`
Source PCB blob SHA: `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`
Supersedes as a fabrication-rule interpretation: the earlier C5/C6 lying-flat study R0.1. It does not modify the source PCB.

## 1. User-locked constraints applied

- MAINBOARD F.Cu tracks: minimum width **1.00 mm**.
- Track-to-track copper edge gap: minimum **1.00 mm**.
- No second copper layer, vias or wire jumpers without explicit user approval.
- CAB-card edge/insertion path: no MAINBOARD component body or protrusion above **16.0 mm** where it intersects the local card-edge sweep.
- Do not move unrelated low-profile parts merely because their 2D footprints overlap a card-plane projection.
- Account for CAB-card components, leads and solder tails on both faces; the bare-card-plane study is not final assembly proof.

## 2. Confirmed C5/C6 component data

Both parts are SR Passives MPEM-4U7R20/100:
- Body: approximately 22 × 11.5 × 19.6 mm.
- Lead pitch: 20 mm.
- Lead diameter: 0.8 mm.
- Existing footprint pad diameter: 2.4 mm; drill 1.0 mm.
- Existing source positions: C5 (30,68), C6 (30,89), both 0°.
- Electrical pad mapping must remain:
  - C5 pad 1 LINE_HOT (net 12); pad 2 LINE_HOT_AC (net 13).
  - C6 pad 1 LINE_COLD (net 7); pad 2 LINE_COLD_AC (net 8).

## 3. Low-profile lying-flat trial

The previously explored low-profile orientation is still the best candidate to investigate before moving the CAB-card tongue or notching a card.

Candidate:
- C5 center (35.6,64.0), rotation 90°.
- C6 center (35.6,92.0), rotation 90°.
- Capacitor body rests on its 11.5 mm-thick side; assumed height above MAINBOARD is therefore approximately **11.5 mm**, below the 16.0 mm local card-edge limit.
- Body projection in XY (using 19.6 mm across X and 22 mm along Y):
  - C5: X=25.8…45.4, Y=53…75 mm.
  - C6: X=25.8…45.4, Y=81…103 mm.
- Approximate rotated pad centers:
  - C5: (35.6,54.0) net 12; (35.6,74.0) net 13.
  - C6: (35.6,82.0) net 7; (35.6,102.0) net 8.

## 4. Card-edge and local copper clearances

Slot center planes: X=24.0, 50.6, 77.2 and 103.8 mm. With 1.6 mm CAB-card PCB, facing surfaces for the Slot 1/2 pair are X=24.8 and X=49.8 mm.

For the lying-flat body envelope X=25.8…45.4:
- Nominal clearance to Slot 1 facing bare PCB surface: **1.0 mm**.
- Nominal clearance to Slot 2 facing bare PCB surface: **4.4 mm**.
- The 1.0 mm side is tight and has no allowance yet for CAB-card components, protruding leads, solder fillets, board insertion tolerance or capacitor body tolerance. The corresponding CAB-card face must be checked and, if needed, reserved as a local no-component/low-profile region. Do not treat 1.0 mm as a proven final assembly clearance.

Existing PWR_0V rail at X=38.4983 mm passes through the capacitor body XY projection. This is not automatically an electrical or mechanical collision: the insulated capacitor case can overhang a surface trace. The lead/pad geometry must nevertheless remain clear.

With the proposed pad centerline X=35.6 and a 1.00 mm-wide PWR_0V trace at X=38.4983:
- Center distance = 2.8983 mm.
- 2.4 mm pad radius = 1.2 mm.
- 1.00 mm track half-width = 0.5 mm.
- Calculated copper edge gap = **1.1983 mm**.
- Nominal margin over the 1.00 mm requirement = only **0.1983 mm**.

This local pad-to-track result is only a static geometric check. It is not proof of the complete route, solder-mask clearance, actual pad shape, manufacturing tolerance or KiCad DRC. Do not reduce the 1.00/1.00 mm design rules to make this candidate fit.

The -12V rail at X=26.195 mm is also nearby, but its exact closest approach must be checked against the complete proposed footprint and all rerouted nets in the PCB geometry audit.

## 5. Electrical routing status — blocking

The four capacitor nets are still not routed for the new geometry:
- Net 12 LINE_HOT
- Net 13 LINE_HOT_AC
- Net 7 LINE_COLD
- Net 8 LINE_COLD_AC

The old R0.4 route graph is predominantly 0.20 mm wide (755 of 763 F.Cu segments). It cannot be made compliant by global widening. The new 1.00 mm width plus 1.00 mm track gap requires a fresh route plan, including the C5/C6 escapes and all existing power/ground rails.

The PWR_0V rail/diagonal connections and -12V rail remain obstacles. No complete legal four-net single-layer route has been demonstrated. A lying-flat placement is therefore a mechanical candidate only, not an accepted electrical placement.

## 6. Backside-of-MAINBOARD option — not assumed

Mounting the capacitors on the underside of MAINBOARD is a different option from laying them flat on the component side. It may move their bodies away from the CAB-card top-side envelope, but introduces a separate bottom-side protrusion envelope:
- capacitor body below the PCB;
- THT lead ends and solder fillets;
- distance to enclosure floor, standoffs, mounting hardware and any wiring;
- accessibility for soldering and later service.

The enclosure-floor clearance and bottom-side mounting arrangement are not yet established in the current mechanical record. Do not select underside mounting or create a B.Cu component/routing plan until that Z-stack is checked. It would also need to preserve the agreed single-sided copper fabrication approach; bottom-side component mounting does not authorize bottom copper routing.

## 7. Decision and next steps

1. Keep the lying-flat C5/C6 trial as the preferred low-profile top-side placement to test first.
2. Build the actual CAB-card component envelope on both facing sides and check the tight 1.0 mm bare-board clearance.
3. Construct coordinate-level F.Cu routes for nets 12, 13, 7 and 8 using 1.00 mm minimum tracks and 1.00 mm minimum track-to-track gaps, plus pad clearances.
4. Check every route against the full copper geometry, including the -12V and PWR_0V rails and all THT pads.
5. If any of the four nets cannot be routed legally, do not move unrelated components, reduce the rules, add jumpers/vias or alter the topology. Report the exact obstruction and compare a different C5/C6 placement or a separately approved mechanical fallback.
6. Only after the four nets route cleanly should a separate PCB candidate be created. Preserve R0.4 unchanged as rollback.

## 8. Status

- Lying-flat geometry recalculated against 1.00 mm track / 1.00 mm track-gap rules: **preliminary static check only**.
- Nominal body height: 11.5 mm.
- Bare card-face clearance: 1.0 mm / 4.4 mm.
- Nearest calculated PWR_0V pad-to-track copper gap: 1.1983 mm.
- Four-net compliant reroute: **not completed**.
- Full CAB-card component envelope: **not checked**.
- Bottom-side MAINBOARD mounting envelope: **not checked**.
- KiCad DRC / 3D Viewer / physical insertion test: **not run**.
- Source PCB: unchanged.
