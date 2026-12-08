# MAINBOARD BUFFER_OUT distribution — supersedes selector-common link R0.1
Date: 2026-12-08
Status: R0.1 two-pole selector link is obsolete after user approval of the 1P8T output-only architecture.

The U6 output is no longer connected to a selector pole common. U6 BUFFER_OUT must instead fan out to all eight cabinet-module input contacts:
- J_SLOT1.4 and J_SLOT1.6
- J_SLOT2.4 and J_SLOT2.6
- J_SLOT3.4 and J_SLOT3.6
- J_SLOT4.4 and J_SLOT4.6
- TP5.1 remains a test point on BUFFER_OUT.

All eight contacts share one net named BUFFER_OUT on MAINBOARD. The cabinet-card local circuits remain independent beyond their respective edge contacts.

The eight module output nets remain separate and route to J_SEL.1–J_SEL.8. J_SEL.9 is the 1P8T common and connects to J_OUTPUT.1 and TP6.1.

The updated route_mainboard_known_nets.py deliberately leaves the BUFFER_OUT fanout and eight output throws for the same-run Freerouting pass. It must not recreate the old U6 → J_SEL.1 selector-common path.

Do not use the historical route coordinates or old 2P8T common-pin assignments from the earlier version of this file.
