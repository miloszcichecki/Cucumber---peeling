# RESTORE POINT R3.27 — precision THT resistor procurement audit

Date: 2026-12-07
Branch: cab-fender-twin-bassman
Previous restore point: RESTORE_POINT_R3.26_2026-12-07.md
Previous restore commit: f1216437962a789049533b5aba356961584e180b
Engineering report commit: 9acdf64ab39e5c63c821531f7438227ca4be2fba

## Completed
- Audited exact 0.1% THT resistor sourcing for the precision feedback/summing network.
- Confirmed the Yageo MFP ordering system supports E192 values and 0.25 W axial parts.
- Confirmed exact Yageo MFP-25BRD52-5K62 exists, but distributor listing is factory special order with 5,000-piece MOQ and 12-week lead time.
- Confirmed TE Connectivity YR1B102KCC is an exact 102 kΩ, 0.1%, 0.25 W axial candidate, but DigiKey listing is not stocked, with 2,000-piece MOQ and 24-week lead time.
- Confirmed stocked Yageo 5.6 kΩ is not an acceptable drop-in for 5.62 kΩ.
- Recorded procurement evidence and open decisions in PRECISION_THT_RESISTOR_PROCUREMENT_AUDIT_R0.1.md.

## Disposition
No resistor substitutions accepted and no simulation baseline changed. The 5.982 kΩ Twin target, exact low-quantity 5.62 kΩ source, and complete priced BOM remain open. The next valid step is paired simulation of 5.982 kΩ vs standard 5.98 kΩ before any design-value change.

## Scope lock
Only Twin Reverb 2x12 Jensen C12N open/semi-open cabinet response and Tweed Bassman 5F6-A 4x10 Jensen P10R enclosure response. No microphone modelling, room/ambience/reverb or other cabinet families. Shared ±12 V / 0 V; THT passives preferred; no selector/buffer design until both cabinet modules are complete.

## Status
Neither cabinet is complete or production-signed-off. Bassman enclosure LF response remains OPEN / NOT FROZEN. Precision BOM procurement remains OPEN. Official TLE2074 SLOJ114/device validation, complete priced BOM, final schematics, PCB and hardware testing remain open.
