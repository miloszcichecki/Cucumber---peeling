# BAJA CV30M1960A — source recovered from Gmail, schematic reconstruction gate

Date: 2026-12-10
Branch: `rebuild/baja-cv30m1960a-schematic-first`

## Original attachments retrieved in this session

Gmail message IDs:
- Latest source email: `1a25b696761d5f91`
- Earlier source email: `1a25b12c056147a5`
- Earlier schematic email, subject "Cab sim": `1a25ae542507214b`

Retrieved originals (available in the active working session):
- `Baja CV30M1960A tube driven cabinet simulator rev 1 060418.GIF` — 3934 × 1076 px; the complete Rev.1 schematic.
- `Baja CV30M1960A speaker simulator rev 1 vero layout (2).png` — 640 × 577 px.
- `Baja CV30M1960A speaker simulator rev 1 vero cuts (1).png` — 480 × 640 px.
- `Новый точечный рисунок - копия.png` — correction detail for 33nF / 5k6 / B25k mid network.
- `IMG_3552.JPG` — prototype gutshot.

The latest two Vero images are duplicates of earlier attachments; they are not the later October 2018 corrected pair. Preserve them as Rev.1 evidence, not as final corrected Vero authority.

## Source circuit transcription checkpoints

The full Rev.1 schematic image is now available and visually readable. Existing endpoint register:
`R043_MASTER_PIN_NODE_REGISTER_DRAFT.csv`

Existing active topology audit:
`R043_ELECTRICAL_PIN_AUDIT_STAGE1.md`

Corrected active shaping-stage trace:
`R043_IC1A_IC2A_S2_TRACE.md`

Corrected mid network:
`MID_R12_R14_RESOLUTION.md`

Key source facts visible in the original schematic:
- Q1 is a 2SK117 input JFET.
- Four TL072 dual op-amp packages are shown.
- S1 is the 3PDT true-bypass footswitch; S2 is the PRE/TUBE selector.
- Main signal path: JFET input buffer → IC1a PRE stage → S2 PRE/TUBE selection → passive filter ladder → IC3a buffer → mid-peaking network → IC4a/IC4b stages → IC3b level output buffer.
- Balanced record output uses IC2b and two 220uF output coupling capacitors to XLR pins 2 and 3; XLR pin 1 is ground.
- Original Rev.1 drawing shows 1M5 input shunt, but the author-confirmed corrected circuit omits it; R31 remains DNP traceability-only.
- The 5k6 / 33nF / B25k mid control correction is recorded separately and supersedes the older Rev.1 mid implementation.
- Do not use the old Vero images as the corrected October 2018 layout/cuts.

## Important data-integrity hold

The source attachments were retrieved and mounted in the active working session, but this text-only GitHub file operation cannot upload binary PNG/GIF/JPG bytes. Therefore this note records the recovered source and filenames; it does not falsely claim the image binaries have been committed to GitHub. They must be added as binary assets using a binary-capable Git upload path.

## Native schematic status

No native `.kicad_sch` is created by this checkpoint. The next deliverable is the actual editable KiCad schematic generated from the source image and reconciled pin/node register, with ERC run in GitHub Actions. Do not convert the old register-derived `.net` export into a claimed schematic; it is not an authoritative native schematic export.

## Electrical holds before release
- Independently verify all 172 active terminal rows against the full source image.
- Keep IC2a pins 1 and 2 separate; R29=10k and C07=330p are the feedback branch.
- Keep R12=12k in series from the strapped P2 wiper/right terminal to MID_IN.
- Confirm C23/C24 polarity from DC operating point before choosing polarized footprints.
- Confirm exact physical switch and potentiometer lug mapping before final PCB.
