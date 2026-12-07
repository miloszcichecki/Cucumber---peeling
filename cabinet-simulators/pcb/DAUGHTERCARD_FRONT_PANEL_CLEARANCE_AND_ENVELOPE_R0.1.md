# Daughtercard envelope and front-panel clearance contract R0.1

Date: 2026-12-08
Branch: `cab-fender-twin-bassman`
Status: binding design constraint; final chassis dimensions and mechanical stack-up remain to be measured.

## 1. CAB-FENDER card envelope correction

The active CAB-FENDER two-module placement is **58 mm × 175 mm**. The two independent Twin and Bassman circuits are packed side-by-side along the 175 mm card length. Retain this envelope for the current design.

The older 120 mm × 58 mm mechanical-authority line in `CAB_FENDER_CARD_PCB_PLACEMENT_AND_GROUND_PLAN_R0.1.md` is superseded for the current R0.7 two-module card. It must not be used to reject the 58 × 175 mm placement. Likewise, old 160 × 78 mm candidate dimensions are not the active placement.

The 58 × 175 mm envelope is a component-placement envelope, not proof of final chassis fit or fabrication readiness. The connector edge geometry and complete mechanical assembly remain provisional.

## 2. Absolute front-panel exclusion

When any daughtercard is fully seated in its MAINBOARD card-edge socket, no part of that card may cross the inner plane of the front panel. This includes:
- PCB laminate and any projecting card-edge region;
- component bodies, IC sockets, trim controls and connectors;
- solder joints and projecting component leads;
- retention tabs, guides and any other card-mounted hardware.

A card that touches or overlaps the panel plane is a mechanical failure. A positive clearance must remain after allowing for assembly and manufacturing tolerances.

This rule applies to the CAB-FENDER Twin/Bassman card, the microphone-simulation card(s), position/axis cards and all future daughtercards that use the same backplane/card-bank arrangement.

## 3. Correct way to resolve a front collision

Do not shorten or reshape the 58 × 175 mm CAB-FENDER card by guesswork.

1. Establish the exact fully-mated seating datum of the chosen edge socket.
2. Place the card in its real installed orientation and derive its forwardmost point, including all component and hardware envelopes.
3. Establish the inner face/plane of the front panel, including folded returns, brackets, nuts, switch bodies and any rearward-projecting hardware.
4. Compare the two envelopes with a positive tolerance allowance.
5. If there is interference, move the MAINBOARD and its socket bank rearward, or revise the backplane mounting position, by the measured interference plus tolerance. Recheck rear cable bend radius, PSU/transformer separation, selector harness, card extraction path, retention bar and chassis mounting.
6. Re-run the same check for every card type; the microphone card must not be allowed to protrude merely because its PCB is shorter or its connector differs.

The MAINBOARD's current 100 × 140 mm outline and chassis position are provisional. Moving the MAINBOARD rearward is an approved mechanical remedy to evaluate; it is not permission to compromise socket support or other clearances.

## 4. Orientation and service constraints retained

- MAINBOARD/backplane lies horizontally.
- Daughtercards stand vertically and are inserted downward from above into upward-facing edge sockets.
- Cards are removed vertically upward after removing the top cover and shared aluminium comb retainer.
- The front panel and its controls remain installed during card service.
- Cards are not hot-swappable; power is disconnected before insertion/removal.
- Preserve the common top retention system and its component/copper keepout.
- Do not use front insertion or front extraction of daughtercards.

## 5. Microphone card

The microphone-card electrical and connector budget is still preliminary; no final PCB envelope is frozen by this note. When its placement is generated, evaluate its complete seated envelope against exactly the same front-panel plane and tolerance rule. The microphone card may be shorter than CAB-FENDER if its circuits permit, but its edge datum, retention interface and front clearance must be compatible with the chassis.

## 6. Required mechanical release evidence

Before freezing the MAINBOARD outline, chassis depth or any daughtercard outline, produce one coordinated, dimensioned mechanical drawing/model showing:
- front-panel inner plane and all rearward-projecting panel hardware;
- MAINBOARD outline, mounting plane and proposed rearward offset;
- edge-socket body, mounting position and fully-mated card datum;
- complete 58 × 175 mm CAB-FENDER card outline and maximum component envelope;
- microphone-card provisional envelope when available;
- top retention bar, card extraction path and required clearances;
- rear cable bend radius and PSU/transformer keepouts.

Acceptance requires positive front-panel clearance for every installed card, with tolerance included. A verbal estimate or PCB-only outline check is insufficient.

## 7. Release status

This contract fixes the front-panel non-protrusion rule and retains the current 58 × 175 mm CAB-FENDER card envelope. It does not claim that the current chassis/backplane placement already passes: the dimensioned front-panel-to-socket stack-up has not yet been completed. No fabrication release is authorized by this document.
