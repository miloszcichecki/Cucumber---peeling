# ACTIVE RESTORE POINT R3.42 — staged microphone expansion architecture

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Previous active checkpoint: R3.41.

## Cabinet PCB workstream — unchanged priority

Continue the matched pair as one release:
1. Twin + Bassman dual cabinet-simulation daughtercard;
2. four-slot MAINBOARD/backplane.

Do not design the PSU PCB. Keep +12 V / PWR_0V / -12 V as provisional shared rails. Do not change R0.7 cabinet filter values/topology without approval and revalidation.

The cabinet PCB pair is not fabrication-ready. Native KiCad sources, actual copper routing, KiCad ERC/DRC, mechanical connector verification, and fabrication outputs remain open.

## R3.42 microphone operating architecture confirmed by user

### Stage 1

- Cabinet card provides Twin and Bassman; select one cabinet at a time.
- First microphone card contains SM57 and MD 421 simulations; select one microphone at a time.
- One manipulator controls the active microphone's virtual position and axis.
- Only one chain is active: one selected cabinet + one selected microphone + one manipulator.
- No simultaneous two-microphone operation is needed initially.

### Stage 2

- Add a second independent microphone channel and second manipulator.
- Fan out the selected cabinet signal to both microphone channels, with buffering as required to avoid loading or altering the cabinet output.
- Each microphone channel independently selects SM57 or MD 421 and has independent position/axis controls.
- Must support SM57+SM57, MD421+MD421, SM57+MD421, and MD421+SM57.
- Output topology (two separate outputs, onboard blend, or downstream mixer) remains open; do not assume an onboard sum.

### Stage 3

- Add further cabinet and microphone cards later.
- Reserve scalable audio/control routing; do not populate or overbuild unused channels now.
- Initial cabinet and first microphone card should not require redesign solely to add the second microphone channel.

## Microphone card constraints

- Both SM57 and MD 421 simulations on the first microphone PCB.
- Card outline same as or smaller than cabinet daughtercard.
- Shared +12 V / PWR_0V / -12 V.
- Position and axis are separate control dimensions.
- Distance/proximity treatment and exact control law remain to be determined from available published data and listening/measurement validation.
- Microphone workstream is separate and must not interrupt or mutate cabinet PCB release artifacts.

## Updated microphone source

`microphone/MICROPHONE_CARD_SM57_MD421_CONCEPT_R0.1.md` has been updated with the confirmed staged operating plan (content revision R0.2; filename retained for continuity).

## Cabinet PCB validation update

`pcb/validate_cab_fender_physical_netlist.py` now audits component counts, passive pad maps, physical TLE2074AIN DIP14 pin mapping, card-edge active-face net order and NC opposite-face convention. This is a manifest consistency audit only; it is not KiCad ERC/DRC, copper connectivity validation, or mechanical release.

## Open cabinet PCB gates

- Native KiCad schematics and PCB sources.
- Exact HONGQIWEI 805 dimensions, pin numbering/orientation, tails, active face and card-edge geometry.
- Coordinated placement and copper routing for both boards.
- Full pad-to-net/copper connectivity audit.
- KiCad ERC/DRC from a real KiCad environment.
- Mechanical fit, drill/etch/assembly outputs and mirrored 1:1 artwork.

## Next cabinet PCB actions

1. Build native schematics and KiCad PCB source from the corrected physical netlist and MAINBOARD connectivity definition.
2. Establish provisional 805 mechanical footprint for layout, explicitly non-release until verified.
3. Place and route both boards as a coordinated pair.
4. Verify all pad-to-net connectivity, feedback-loop layout, rails, AGND/PWR_0V separation and jumper list.
5. Run KiCad ERC/DRC; do not claim those checks without tool output.
6. Generate fabrication outputs only after all mechanical and electrical gates pass.

## Restore rule

Resume from `ACTIVE_PROJECT_STATE.md` and this R3.42 checkpoint only. Earlier restore points remain immutable history.
