# MAINBOARD TONER-TRANSFER REDESIGN AUDIT R0.1 — 2026-12-08

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Source: `cabinet-simulators/pcb/MAINBOARD_4SLOT_MOUNTING_CANDIDATE_R0.4.kicad_pcb`
Source blob SHA: `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`
Fabrication baseline: home toner transfer + chemical etching.

## 1. User-confirmed manufacturing rules

- Minimum F.Cu track width: **1.00 mm**.
- Minimum edge-to-edge gap between different copper tracks: **1.00 mm**.
- These are mandatory routing targets, not aspirational preferences.
- Prefer wider tracks and gaps when space permits.
- Do not use the former 0.20 mm / 0.40–0.50 mm assumptions as routine design rules.
- This rule is specifically about track width and spacing. Existing component pad dimensions/pitches are fixed by the selected THT parts and must be audited separately; do not silently claim that every pad-to-pad gap can be made 1.00 mm without changing components.

## 2. Source PCB structural audit

Parsed directly from the KiCad text file; no PCB modifications were made.

- Board outline: **140 × 170 mm**.
- PCB thickness: 1.6 mm.
- F.Cu segments: **763**.
- Total routed F.Cu segment length: approximately **3,750.1 mm**.
- Width distribution:
  - 0.20 mm: 755 segments (98.95%).
  - 0.45 mm: 7 segments.
  - 0.15 mm: 1 segment.
- Track coordinate envelope: X=6.92…126.81 mm, Y=10.00…150.86 mm.
- All parsed routed segments are on F.Cu; no B.Cu segments were found in this segment audit.
- The present board therefore does not meet the new toner-transfer width requirement anywhere as a complete routing solution. A full routing redesign is required, not a local C5/C6 patch.

## 3. Routing-density observations

A coarse 20 × 20 mm coordinate binning of segment midpoints identifies the strongest congestion zones:

| Region (mm) | Segments | Approx. routed length | Distinct nets |
|---|---:|---:|---:|
| X=100–120, Y=120–140 | 110 | 177.9 mm | 11 |
| X=100–120, Y=100–120 | 93 | 158.9 mm | 6 |
| X=100–120, Y=80–100 | 44 | 152.7 mm | 9 |
| X=60–80, Y=140–160 | 17 | 245.4 mm | 4 |
| X=80–100, Y=120–140 | 10 | 230.0 mm | 6 |
| X=80–100, Y=60–80 | 9 | 290.0 mm | 6 |

This is a coarse density indicator, not a clearance calculation or proof that these bins are unroutable. It does show that the slot/output region on the right and the upper connector region need deliberate re-layout.

## 4. Board-size flexibility: front-to-back axis

The current 140 × 170 mm outline is a baseline only. User explicitly authorizes evaluating a larger MAINBOARD dimension in the enclosure front-to-back direction if the 1.00/1.00 mm routing rules cannot be met otherwise.

Important constraints:
- Preserve the four 805 card slots and their 26.6 mm pitch unless a separately reviewed mechanical reason requires otherwise.
- Preserve vertical CAB cards and their established 50 × 200 mm mechanical envelope.
- The existing slot centers are X=24.0, 50.6, 77.2 and 103.8 mm at Y=137 mm.
- Existing track envelope ends at Y=150.86 mm; the current board edge is Y=170 mm. Therefore simply extending the board edge beyond Y=170 creates extra perimeter area, but does not by itself remove congestion inside X=100…120, Y=80…140.
- A longer board can help only if the component/block layout and routing are intentionally redistributed into the added front-to-back area. Do not enlarge the board without a concrete placement/routing reason.
- Evaluate at least the existing 170 mm depth against sensible longer candidates (for example 185 mm and 200 mm) in a separate mechanical/routing study. These are comparison candidates, not approved final dimensions.
- Before accepting a longer outline, verify enclosure depth, mounting-hole access, card insertion/removal, retainer, connector access, and cable bend/clearance.

## 5. Required redesign workflow

1. Preserve R0.4 as the untouched reference.
2. Build a connectivity/block map from the existing nets and components before moving anything.
3. Identify which blocks can be rearranged without changing circuit topology.
4. Evaluate 170 / 185 / 200 mm front-to-back board-depth scenarios with the same four-slot geometry.
5. Establish a routing strategy for 1.00 mm tracks and 1.00 mm track-to-track gaps, on one copper side unless user approves another manufacturing approach.
6. Re-layout before routing; do not attempt to inflate the existing 0.20 mm tracks in place.
7. Produce a coordinate-based feasibility report for each congested region and identify any nets that cannot be routed under the constraints.
8. Only after a complete route is shown should a new PCB candidate be created. Preserve the baseline and do not commit a partial/half-routed board.
9. Any candidate needs a static geometry audit for track width and copper clearances. KiCad DRC, 3D checks and physical etch tests must be reported only if actually performed.

## 6. Status at R0.1

- Source PCB fetched from the correct repository and branch and hash verified.
- Text-level structural and routing-density audit completed.
- No footprints, tracks, outline, holes, or electrical nets were changed.
- No KiCad DRC, 3D Viewer, autorouter, or physical fabrication test was run.
- Next work: connectivity/block map, then placement scenarios with longer front-to-back outline options.
