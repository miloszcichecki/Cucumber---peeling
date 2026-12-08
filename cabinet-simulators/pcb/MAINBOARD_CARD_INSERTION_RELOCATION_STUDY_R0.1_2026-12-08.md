# MAINBOARD card insertion relocation study R0.1
Date: 2026-12-08
Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Source PCB: `cabinet-simulators/pcb/MAINBOARD_4SLOT_MOUNTING_CANDIDATE_R0.4.kicad_pcb`
Source SHA: `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`

## 1. Purpose and method
Evaluate whether the four 50 × 200 mm upright CAB cards can be inserted without raising the cards or changing their dimensions. This is a geometric placement study only. The original R0.4 board was not edited.

Working card plane X coordinates: 24.0, 50.6, 77.2, 103.8 mm.
For screening, use a conservative horizontal keep-out corridor of ±1.2 mm around each card plane (1.6 mm card thickness plus 0.4 mm total assembly allowance). The long card edge occupies Y=37…237 mm; its overlap with MAINBOARD is Y=37…170 mm.

## 2. Measured source conflicts and minimum lateral corrections
The prior R0.1 insertion audit identified the following definite footprint-body conflicts. The values below are measured from F.Fab body outlines, with the additional keep-out corridor above applied for the proposed clearances.

| Slot | Component | Source body X (mm) | Proposed geometric remedy |
|---|---|---:|---|
| J_SLOT1 X=24.0 | C5 | 19.0…41.0 | Rotate 90° and relocate to approx. (35.5,63) |
| J_SLOT1 X=24.0 | C6 | 19.0…41.0 | Rotate 90° and relocate to approx. (35.5,91) |
| J_SLOT2 X=50.6 | R4 | 48.85…55.15 | Rotate 90° and relocate to approx. (45.3,68) |
| J_SLOT2 X=50.6 | R5 | 48.85…55.15 | Rotate 90° and relocate to approx. (45.3,89) |
| J_SLOT3 X=77.2 | JP_PAD | 73.5…82.5 | Relocate to approx. (85,78.5) |
| J_SLOT4 X=103.8 | C7 | 100.5…103.5 | Shift left to approx. (98.25,105) |

Coordinates in the remedy column are trial placement targets, not committed footprints. The C5/C6 proposal rotates their 22 × 11.5 mm body footprint so its narrow dimension crosses the card-slot axis; the pair is staggered longitudinally to avoid overlapping each other.

## 3. Secondary clearances to include in the same placement pass
These items are not all confirmed body intersections, but should be corrected or deliberately cleared rather than left marginal:

| Component | Proposed trial change | Reason |
|---|---|---|
| R1 | shift approx. 2 mm left | its right pad approaches/overlaps the conservative J_SLOT1 corridor |
| U6 (TLE2071AIP DIP-8) | shift approx. 1 mm right | nearest pad row leaves only a very small margin to J_SLOT1 corridor; socket/solder allowance needed |
| R2, R3 | shift approx. 2.1 mm right | improve pad-edge clearance at J_SLOT2 |
| R8 | shift approx. 3 mm left | its body currently approaches/crosses the J_SLOT3 corridor |
| C8 | shift approx. 1.5 mm left | its body is close to the J_SLOT3 corridor |

The proposed targets leave plausible geometric room between adjacent slot corridors and existing board edges/components. They do not prove global non-overlap: all moved parts must be checked together against every footprint, pad, mounting feature and the full 4-slot keep-out set before a new board is accepted.

## 4. Is component relocation plausible?
**Yes — at the placement level, there is a credible no-card-lift route.** The most effective moves are rotations of C5/C6 and R4/R5, rather than translating the wide bodies directly across a slot. JP_PAD and the small decoupling capacitors have nearby alternative placement regions. The R1/U6 and R2/R3 margins also appear recoverable with small shifts.

However, this cannot be implemented as footprint-only moves. Pads are connected to the existing single-sided F.Cu routing; moving/rotating the listed parts requires rerouting the affected nets, preserving topology and checking for shorts/clearance. No footprints or tracks have been changed in this study because a partial move with disconnected or stale tracks would be an unsafe PCB deliverable.

## 5. Card-lift alternative — approximate scale
The largest confirmed obstruction is the C5/C6 film-capacitor body. Its manufacturer/footprint description gives a body height of approximately 19.6 mm above the board when mounted in the current orientation. If the card's lower edge were raised above this body instead of relocating it, the theoretical minimum lift would be about 19.6 mm; adding a modest 1 mm assembly clearance gives **about 20.6 mm**.

That is a substantial lift, not a fraction of a millimetre. It would require a correspondingly longer insertion tongue / altered card edge engagement to retain the same connector engagement, and it would consume roughly 20.6 mm of the rack's vertical allowance. This is only a conservative envelope estimate; exact lift must be based on the actual capacitor body orientation and delivered part, plus the real 805 connector geometry. The other obstructions (axial resistors, JP header, small ceramic capacitors) are shorter and do not set the maximum while C5/C6 remain in place.

## 6. Disposition / next engineering step
1. Keep the 50 × 200 mm card and current 805 slot coordinates unchanged for now.
2. Create a separate MAINBOARD placement/routing revision from R0.4.
3. Apply the trial placements above, then reroute every affected net; do not delete any component or alter electrical topology.
4. Re-run a complete footprint/pad/track keep-out audit for all four full-depth card planes.
5. Only after static geometry is clean, open in KiCad 9, run DRC and inspect 3D/mechanical fit using the actual 805 connector and component models.

No KiCad DRC, 3D Viewer collision test or physical mock-up was run. No PCB file was modified by this study. R0.4 remains the unchanged rollback point.
