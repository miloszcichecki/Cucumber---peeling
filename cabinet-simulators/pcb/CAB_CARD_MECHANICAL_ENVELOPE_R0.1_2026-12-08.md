# CAB speaker card mechanical envelope R0.1 — binding dimensions

Date: 2026-12-08
Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Status: binding dimensional correction; detailed connector datum and component placement remain to be verified.

## Approved card envelope

- **Vertical card height: 50.0 mm.**
- **Front-to-back card length: 200.0 mm.**
- PCB thickness: 1.6 mm nominal, unless the selected fabrication stack specifies otherwise.
- The 200 mm dimension follows the enclosure front-to-back axis.
- The 50 mm dimension is the vertical height in the installed rack.
- This is the only active mechanical envelope for the speaker cards.

## Superseded geometry

All earlier speaker-card outline variants and their derived placement/clearance studies are obsolete. They are not active design inputs and must not be copied, measured against, or cited as current targets. Obsolete placement artifacts have been removed from the active branch. Historical checkpoint commits are retained for rollback and are not current design sources.

## MAINBOARD implications

- Existing MAINBOARD outline candidate remains 140 × 170 mm; this is a separate board dimension and is not the card envelope.
- Existing slot centre references remain X=24.0, 50.6, 77.2, 103.8 mm, Y=137.0 mm, pitch 26.6 mm, pending mechanical revalidation against the corrected card.
- Do not assume the previous 805 connector orientation, card insertion edge, card datum, or card swept volume remains valid merely because the slot footprints are unchanged.
- Rebuild the card outline and both-face component placement at 50 × 200 mm first. Then derive the mating edge, connector orientation, insertion path, and card swept-volume corridors from the actual board and delivered 805 connector.
- Do not use any former card outline or former insertion-corridor calculation as a clearance pass.

## 14 mm local height rule

The 14.0 mm maximum MAINBOARD assembly height remains a local target only inside the true card insertion corridor. It is not a global board height cap. The corridor must be reconstructed from the corrected card outline, connector, mating depth, both-face component envelopes, lead/solder protrusions, movement and tolerances.

Taller MAINBOARD parts outside the corridor must clear the full component envelopes on both faces of the corrected card. Low-profile parts are not to be moved solely because their 2D footprints overlap an obsolete projected card plane.

## Release status

- Corrected card dimensions recorded: complete.
- Corrected card PCB outline and two-face placement: pending.
- Actual 805 mating datum and insertion path: pending physical measurement / controlled drawing.
- MAINBOARD 3D insertion-corridor audit: pending corrected card and connector geometry.
- No mechanical fit or fabrication release is claimed by this document.
