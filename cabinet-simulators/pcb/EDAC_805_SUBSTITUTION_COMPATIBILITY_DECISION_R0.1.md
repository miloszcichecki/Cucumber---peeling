# EDAC substitution check for the 805 16P card-edge interface — R0.1

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Decision scope: whether an EDAC card-edge connector can replace the selected HONGQIWEI 805 16P socket on CAB-FENDER daughtercards and the four-slot MAINBOARD.

## User direction

The user authorized considering an EDAC connector instead of the 805 socket, on the expectation that an EDAC part may be an exact mechanical/electrical equivalent. This is a candidate search direction, not blanket approval to substitute a non-equivalent part.

## EDAC candidate checked

**EDAC 306-016-521-102**
- Series 306; 16 contacts; 521 PC tails; mounting option 102 (Ø3.25 mm holes).
- Single-centreline contact row, 3.96 mm pitch.
- Accepts card thickness 1.37–1.78 mm.
- Tail size 0.94 × 0.38 mm; tail length 3.18 mm.
- Drawing gives overall length 71.27 mm and mounting-hole centre spacing 67.56 mm.
- Contact plating: gold on mating area, tin on tails, nickel underplate.
- 5 A continuous current rating; maximum contact resistance 10 mΩ.

Authoritative manufacturer ordering guide:
https://files.edac.net/edac/content/series/og/English/EDAC%20306%20316%20356%20Series%20Card%20Edge%20Connectors%20English%20Ordering%20Guide.pdf

Exact part drawing:
https://www.ic-components.kr/files/f6/306-016-521-102.pdf

## Compatibility result: NOT A DROP-IN REPLACEMENT

The EDAC 306-016-521-102 is not proven mechanically identical to the HONGQIWEI 805 16P:
- EDAC drawing dimensions are 71.27 mm overall length and 67.56 mm mounting-hole spacing; the current 805 seller-level envelope was approximately 53 mm body length and 46 mm hole spacing.
- EDAC uses a single centreline contact/tail row at 3.96 mm pitch. The selected 805 interface is represented as eight active logical positions on one daughtercard face and eight opposing NC positions. These contact constructions must not be conflated.
- EDAC accepts a 1.37–1.78 mm card, but this alone does not validate the current card thickness, edge-pad length, contact wipe, bevel, or insertion depth.
- The EDAC connector's gold mating contacts do not establish that untreated or home-tinned DIY card-edge pads are an approved mating finish. The card-edge finish remains a separate acceptance issue.
- Its through-hole tail and mounting-hole coordinates differ from the provisional 805 envelope; the PCB and chassis layout would need redesign around the EDAC drawing.

## Design decision

1. Keep the 805 16P interface as the controlled baseline until a real manufacturer drawing or physical sample for the user's exact 805 part is available.
2. Keep EDAC 306-016-521-102 as a **separate redesign candidate**, not as a footprint alias or automatic substitution.
3. Do not copy the 805 footprint, pin numbering, board outline, or card-edge pads into an EDAC footprint.
4. If EDAC is selected after procurement/fit review, create a new exact footprint from the manufacturer's drawing, regenerate daughtercard and backplane interfaces together, and run a 1:1 paper/PCB coupon and insertion/contact test.
5. The current placeholder footprints remain explicitly non-fabrication geometry. No edge fingers, drill files, or fabrication outputs are released by this decision note.

## KiCad implementation note

A stock KiCad library footprint may be used only after its exact pad/tail and mounting geometry is compared with the EDAC drawing. Library presence is not proof of correct variant. If no exact match exists, create a project-local footprint with the EDAC order code in its name and include the drawing revision/source in its description.

## Current release boundary

CAB-FENDER and MAINBOARD are still unrouted and not fabrication-ready. This note resolves only the substitution question: the checked EDAC 306 part is a credible manufacturer-documented card-edge connector, but it is not an exact drop-in for the presently modelled 805 interface.
