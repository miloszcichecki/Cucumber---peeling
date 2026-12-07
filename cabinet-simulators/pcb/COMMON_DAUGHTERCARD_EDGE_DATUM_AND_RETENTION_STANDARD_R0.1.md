# COMMON DAUGHTERCARD EDGE DATUM AND TOP RETAINER STANDARD R0.1

Date: 2026-12-08
Branch: `cab-fender-twin-bassman`
Status: binding system architecture rule; numerical chassis datum remains to be dimensioned.

## 1. One common insertion datum

All plug-in daughtercards in this cabinet-simulator chassis shall share one mechanical edge-connector datum. This applies to:
- CAB-FENDER / speaker-response cards;
- microphone-simulation cards;
- microphone selector cards;
- output/interface cards;
- power-distribution or power-interface cards, where implemented as plug-in cards;
- every future card using the common backplane architecture.

The edge-contact region of every card shall begin at the same defined coordinate relative to the card's front-facing end. The mating edge sockets on MAINBOARD shall sit on one common straight line and share the same orientation and insertion datum. No card family may introduce an arbitrary connector setback or forward projection.

## 2. Common front reference

Define a single chassis front reference plane, F0, at the inner face of the front panel. Define a common card-front datum, C0, from F0 using the final measured assembly stack-up. Every card drawing and placement generator shall reference C0 and the common edge-contact datum, not an independently chosen local origin.

When fully seated, the complete card envelope (laminate, components, sockets, leads, solder joints, connector overhang and card-mounted hardware) must remain behind F0 with positive assembly/manufacturing clearance. This requirement applies to every card type.

## 3. Shared top retention bar

Provide one continuous, removable top retaining flat/bar spanning the complete card-bank width. It shall retain all installed cards simultaneously, with a compliant or clearance-controlled interface so that it prevents upward withdrawal but does not bend the cards or impose high clamping force.

- The bar is a retention stop, not a press or structural clamp.
- Contact/retention lands shall be aligned across all card positions.
- Use broad, smooth contact surfaces or suitable insulating/compliant pads; avoid point loading and copper/component contact.
- Establish a positive mechanical stop and controlled clearance so the bar cannot be tightened enough to bow a PCB.
- The bar and its fasteners must remain outside component, solder-joint, connector and extraction-path keepouts.
- Cards remain non-hot-swappable; power must be disconnected before insertion/removal.
- Cards are inserted downward from above and extracted upward with the front panel left installed.

## 4. MAINBOARD and future-card rules

MAINBOARD shall place all daughtercard sockets on the common connector line. The four existing 805 socket footprints are provisional until the exact part drawing, card thickness, contact geometry and mating depth are verified. The connector pitch and card-contact geometry shall not be changed independently between card types.

Every future card placement source shall include explicit mechanical parameters for:
- common card-front datum C0;
- common edge-contact start coordinate and contact length;
- card thickness and bevel;
- seated socket mating depth;
- full component/hardware envelope;
- shared retainer land and keepout;
- positive front-panel clearance.

A new card must conform to the system datum. Do not solve an outlier by moving the entire MAINBOARD or retainer after the common datum has been frozen.

## 5. Release checks

Before mechanical freeze, create a coordinated 1:1 assembly drawing/CAD model showing the front-panel inner plane F0, card-front datum C0, all socket mating datums on one straight line, all seated card envelopes, and the continuous top retaining bar. Check worst-case tolerances and confirm that the bar retains every card without PCB deflection.

The exact numerical setback, retainer height, pad thickness, socket line coordinate and chassis mounting position remain OPEN until actual chassis and connector dimensions are available. Do not invent these dimensions or mark the mechanical assembly fabrication-ready before verification.

## 6. Current card envelope

The active CAB-FENDER two-module card remains 58 × 175 mm. Its card-edge start and seated front clearance shall be dimensioned to this common datum. Do not revert to the superseded 120 × 58 mm or 160 × 78 mm candidates.
