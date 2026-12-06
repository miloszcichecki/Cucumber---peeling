# CAB-FENDER reference configuration check R0.1

**Date:** 2026-12-06  
**Scope:** only the two approved Fender reference profiles.

## Electrical impedance correction

The speaker impedances stated in the current project specification are 8 ohm per driver. If all drivers in each cabinet are wired in parallel:

- CAB-F1 Twin Reverb 2x12: 8 ohm || 8 ohm = **4 ohm nominal**.
- CAB-F2 Tweed Bassman 5F6-A 4x10: 8 ohm || 8 ohm || 8 ohm || 8 ohm = **2 ohm nominal**.

Therefore the earlier conversational summary that labelled the Bassman assembly as 8 ohm was incorrect. The controlling project specification says 2 ohm for four 8-ohm drivers in parallel. Do not design or label the Bassman output as 8 ohm unless the reference wiring is deliberately changed and documented. This impedance is the loudspeaker reference load, not an electrical load that the low-level analog filter output must drive; the cabinet simulator output should be designed to its separately declared rack load.

## Mechanical dimensions and volume status

The geometric internal dimensions in the R0.2 checkpoint are derived from reproduction shell dimensions and nominal wall thicknesses. They are provisional geometry assumptions, not verified factory drawings or acoustic net volumes. Do not use them to claim a measured cabinet tuning, exact rear aperture, driver centre coordinates or baffle modal response.

The 72.925 L Twin and 75.356 L Bassman values are gross internal geometric estimates before subtracting drivers, braces, baffle intrusions and other displaced volume. They are not sealed-box Vb values and do not establish an equivalent sealed-box alignment for either open-back combo.

## Release gate

- Twin speaker reference wiring: 4 ohm nominal if both 8-ohm drivers are parallel.
- Bassman speaker reference wiring: 2 ohm nominal if all four 8-ohm drivers are parallel.
- Analog CAB output load: OPEN and must be specified independently of speaker impedance.
- Exact cabinet dimensions, rear aperture, baffle geometry and net acoustic volume: OPEN pending a traceable reproduction drawing or measured cabinet.
- No complete electrical circuit, BOM, PCB or fabrication release is implied.
