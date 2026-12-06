# RESTORE POINT R3.26 — Bassman 5F6-A enclosure evidence audit

Date: 2026-12-07
Branch: cab-fender-twin-bassman
Previous restore point: RESTORE_POINT_R3.25_2026-12-06.md
Previous restore commit: 41c09e5839d41d30adb51c3eafcf2f5a3a1029a2
Engineering report commit: 626f841e2f501ba25c5a5fa874f5f246c7232d46

## Completed
- Audited historical and replacement-cabinet evidence for the narrow-panel Tweed Bassman 5F6-A 4x10.
- Compared the previous vented model against documented cabinet dimensions.
- Recorded the evidence, geometric sanity check, limitations and disposition in BASSMAN_5F6A_ENCLOSURE_EVIDENCE_AUDIT_R0.1.md.

## Key finding
- Fender's explicit description of two large round ports concerns the 1952 TV-front 1x15 Bassman, not the later narrow-panel 4x10 5F6-A.
- Approximate external 5F6-A cabinet dimensions 23 x 22.5 x 10.5 inches, with illustrative 0.75-inch walls, yield only about 66.6 L gross internal rectangular envelope before subtracting drivers, baffle, chassis and bracing.
- The previous 75.4 L NET vented model exceeds that envelope. It is withdrawn from the physical 5F6-A reference target; keep only as an exploratory vented-box experiment.
- Exact 5F6-A rear-panel geometry and net acoustic volume remain unverified. Do not freeze either sealed or ported LF alignment until that evidence is obtained.

## Scope lock
Only Twin Reverb 2x12 Jensen C12N open/semi-open cabinet response and Tweed Bassman 5F6-A 4x10 Jensen P10R enclosure response. No microphone modelling, room/ambience/reverb or other cabinet families. Shared ±12 V / 0 V; THT passives preferred; no selector/buffer design until both cabinet modules are complete.

## Status
Bassman enclosure LF response is explicitly OPEN / NOT FROZEN. Twin model unchanged. Neither cabinet is complete or production-signed-off. Remaining work includes validated enclosure geometry/acoustic response, official TLE2074 SLOJ114/device validation, complete priced BOM, final schematics, PCB and hardware testing.
