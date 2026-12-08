# MAINBOARD Variant 2 — static pad geometry audit R0.1
Date: 2026-12-08

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Audited PCB: `cabinet-simulators/pcb/MAINBOARD_VARIANT_2_PLACEMENT_BASE_R0.1_2026-12-08.kicad_pcb`
PCB blob SHA: `46391ba5484c29ecc7fdf943ab8dc8d28357e915`
Reference restore: R4.20, commit `66e75660e4fe58197aaeaff1920e845f281dcf9f`

## 1. Scope and hard limitation

The Variant 2 board contains 38 footprints, 155 pads, **0 F.Cu track segments, 0 vias and 0 copper zones**. This is an unrouted placement base.

Consequently:
- There are no existing track widths to measure.
- There are no existing track-to-track clearances to measure.
- There are no existing track-to-pad clearances to measure.
- This audit cannot yet prove that a complete 1.00 mm track / 1.00 mm copper-edge-gap single-sided route will fit.

This is not a failure of an existing route: no route exists yet. The correct next step is a deliberate routing feasibility study against the pad/footprint geometry, followed by placement changes where necessary. Do not treat this placement base as fabrication-ready.

## 2. Fixed pad geometry exceptions

The following values are calculated directly from the pad dimensions and pitch in the current KiCad PCB/footprints. For equal-width adjacent pads on a straight 2.54 mm pitch, nominal edge gap = 2.54 mm − pad width.

| Ref / footprint group | Pad size | Pitch | Nominal adjacent pad-edge gap | Consequence |
|---|---:|---:|---:|---|
| J_SLOT1…J_SLOT4 (805 placeholder) | 2.20 mm | 2.54 mm | **0.34 mm** | No routing between adjacent pads; escape outward |
| J_SEL (FCI 75869-132LF candidate) | 1.70 mm | 2.54 mm | **0.84 mm** | No routing between adjacent pads; escape laterally/outward |
| JP_PAD (2×3 header) | 1.80 mm | 2.54 mm | **0.74 mm** | No routing between adjacent pads |
| U6 DIP-8 / U7 DIP-14 | 1.60 mm | 2.54 mm | **0.94 mm** | No routing between adjacent pads |
| Typical axial resistor pads | 1.60 mm | 10.16 mm | 8.56 mm | Ample nominal pad gap; routing still needs 1.00/1.00 check |

These are fixed footprint land clearances, not permission to reduce the 1.00 mm track-width or track-edge-clearance rules. Do not route a trace through any of the listed sub-1.00 mm pad gaps. The pad geometry itself must remain suitable for the selected through-hole part and home soldering; do not shrink pads merely to manufacture an apparent clearance pass.

The table reports nominal one-dimensional pad-edge gaps for the specified regular pitch. It does not replace a full copper-shape clearance check for rotated pads, thermal/annular geometry, or nearby unrelated pads.

## 3. What the current geometry says about J_SEL

The existing single 2×4 J_SEL candidate remains a valid *candidate to test*, not yet a mechanically or electrically approved connector solution.

- Its pad pitch and pad size create 0.84 mm nominal adjacent pad-edge gaps.
- The eight signals must escape from the pad field without routing between adjacent pads.
- All eight selector feeds remain independent.
- They still converge on one external physical 1P8T selector.
- The connector must not be split into two or four connectors unless the broad-corridor routing and full mechanical/cable study demonstrate that the single 2×4 cannot be used.

A small fixed pad gap at J_SEL alone does not prove that the connector is unusable. The decisive test is whether all eight signals can escape cleanly and reach the rest of the board while preserving the 1.00 mm minimum trace width and 1.00 mm minimum copper-edge clearance.

## 4. Routing feasibility order

The next board study must explicitly test these areas, in this order:

1. **805 slot interfaces:** pad escape direction and access to broad +12V, -12V, PWR_0V, CAB_INPUT, AGND and eight independent output paths. The actual 805 pad fields are the tightest fixed-pitch interfaces in this board.
2. **Power entry and trunks:** +12V, -12V and PWR_0V sized after checking the actual card load/current and voltage-drop budget. Keep AGND separate.
3. **C5/C6 direct-solder lands:** preserve the approved no-drill, F.Cu-only, underside-mounted implementation; provide wide escapes for LINE_HOT, LINE_HOT_AC, LINE_COLD and LINE_COLD_AC without neck-downs.
4. **Audio input and output blocks:** maintain separate HOT/COLD paths and keep sensitive input routing away from supply/return congestion where practical.
5. **DIP and resistor blocks:** verify pad escapes and placement corridors; do not route between the 0.94 mm DIP pad gaps.
6. **J_SEL 2×4:** test all eight lateral escapes and the eight independent routes to it only after the slot output escape corridors are understood.

For each route candidate, measure:
- minimum and distribution of track widths;
- minimum track-to-track copper-edge clearance;
- track-to-pad copper-edge clearance;
- pad-to-pad exceptions;
- neck-downs, acute slivers, isolated islands and long parallel minimum-gap sections;
- unrouted nets and any unintended shorts.

Hard lower bounds remain **1.00 mm track width and 1.00 mm copper-edge clearance**. Wider and larger are the design target. F.Cu only; no B.Cu, vias or wire jumpers without explicit approval.

## 5. Decision gate — do not redesign blindly

Do not change the selector connector hierarchy based only on the pad gap. First build a realistic routing corridor study from the current placement. If the single 2×4 cannot be escaped/routed without violating the hard copper rules, test placement changes and/or board-outline changes. Only if that still fails, evaluate two separate 4-pin connectors; four 2-pin connectors remain the last resort.

Likewise, do not declare that the whole board must be restarted until the routing study shows which blocks cannot coexist. The current Variant 2 is already a clean unrouted starting point; preserve the R0.4 electrical baseline and Variant 1 candidate untouched.

## 6. Validation status

- KiCad PCB text file fetched and inspected.
- Footprint count, pad count, track count, via count and zone count inspected.
- Nominal fixed-pitch pad gaps calculated from current pad dimensions.
- **No routing feasibility proof yet.**
- **No KiCad CLI parse/DRC run yet.**
- **No 3D assembly or card-insertion validation yet.**
- **Not fabrication-ready.**

This audit deliberately distinguishes measured fixed pad geometry from track geometry that does not exist yet.
