# RESTORE CHECKPOINT R3.71 — 2026-12-08

## Repository
- Repository: `miloszcichecki/Cucumber---peeling`
- Branch: `cab-fender-twin-bassman`

## Mechanical rule added
- MAINBOARD design updated in commit `7ff56e52e80082fbc8d1ed3eaa5acb0b53378e4e`.
- New binding system contract: `cabinet-simulators/pcb/DAUGHTERCARD_FRONT_PANEL_CLEARANCE_AND_ENVELOPE_R0.1.md`.
- Contract commit: `31a6e24d118624e43885f74cb9cf8f86428607e9`.

## Binding decisions
- Active CAB-FENDER Twin/Bassman daughtercard envelope remains **58 × 175 mm**. The two modules are packed side-by-side along the 175 mm card length. The older 120 × 58 mm line in the earlier placement/ground plan is superseded for this active design.
- Every daughtercard, including future microphone cards, must remain entirely behind the inner front-panel plane when fully seated in MAINBOARD. No PCB, component, socket, solder joint or card hardware may project into the front-panel volume.
- If the current installed geometry would collide with the panel, move MAINBOARD and its card-socket bank rearward by the measured interference plus tolerance. Do not shorten the CAB-FENDER card by guesswork.
- MAINBOARD remains a horizontal backplane; cards are vertical and insert downward from above into upward-facing sockets. Top extraction and front-panel service constraints remain in force.
- The current MAINBOARD 100 × 140 mm outline and chassis position are provisional. A dimensioned panel-to-socket-to-card stack-up is still required before mechanical freeze.

## Next mechanical engineering action
Create a coordinated dimensioned assembly drawing/model including the actual front-panel inner plane and rearward hardware, selected socket's fully-mated seating datum, complete installed card/component envelopes, MAINBOARD position, retention bar, rear cable bend radius, and PSU/transformer clearances. Apply the same front-plane check to the microphone card when its placement exists.

## Release boundary
This checkpoint records the constraint and documentation correction; it does not claim that the current chassis assembly passes the front-panel clearance test. CAB-FENDER placement is not yet a fabrication release. Electrical routing and connector mating details remain open.
