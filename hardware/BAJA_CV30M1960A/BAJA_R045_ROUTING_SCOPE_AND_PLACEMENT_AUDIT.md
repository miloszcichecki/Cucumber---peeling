# BAJA R045 — component-PCB routing scope and placement correction

User direction: Vero is a visual/layout reference only. The deliverable is a newly designed component PCB, not a Vero/stripboard reproduction.

## R045 change
- Carried forward the R044 THT pad/net assignment draft.
- Moved the S2 off-board control connector origin from X=55 mm to X=72 mm at Y=121 mm.
- This separates S2 pads 1–3 from the S1 9-way control connector. The previous R044 origins (S1 X=40 mm, S2 X=55 mm) caused physical overlap: S1 pads 7–9 overlapped S2 pads 1–3.
- No net names or logical terminal assignments were changed.
- No Vero copper strips or cuts are reproduced on this board.

## Still pending
- Freerouting on the R045 placement.
- Import of SES and KiCad DRC.
- Review of unconnected nets, footprint mapping, and exact off-board switch/pot hardware.
- Production output remains blocked until DRC and electrical source checks pass.

This is an intermediate component-PCB placement candidate, not a fabrication release.
