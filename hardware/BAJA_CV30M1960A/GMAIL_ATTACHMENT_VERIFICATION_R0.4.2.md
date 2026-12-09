# BAJA CV30M1960A — Gmail attachment verification R0.4.2

Date: 2026-12-09
Branch: `restore/baja-r0.4.2-gmail-verified`
Parent: `restore/baja-r0.4.1`

## Mail checked

Mailbox thread searched for `CV30M1960A`, `Bajaman`, `vero cuts`, and attachments.
Latest matching message:
- Date: 2026-12-09 15:25:54 UTC
- From: user's connected Gmail sender
- Subject: no subject
- Message ID: `1a25b696761d5f91`
- Two attachments:
  - `Baja CV30M1960A speaker simulator rev 1 vero layout (2).png`
  - `Baja CV30M1960A speaker simulator rev 1 vero cuts (1).png`

Earlier message checked:
- Date: 2026-12-09 13:51:16 UTC
- Message ID: `1a25b12c056147a5`
- Attachments include `IMG_3552.JPG`, `Новый точечный рисунок - копия.png`, `Baja CV30M1960A speaker simulator rev 1 vero cuts.png`, and two copies of the Rev.1 Vero layout.

## Image verification

| Attachment | Dimensions | SHA-256 (first 16 hex) | Result |
|---|---:|---|---|
| Latest email: Vero layout (2).png | 640 × 577 | 6276cb11ed651b62 | Byte-identical to both earlier Vero layout attachments |
| Latest email: Vero cuts (1).png | 480 × 640 | 1072827328e735d7 | Byte-identical to earlier Vero cuts attachment |
| Earlier: `Новый точечный рисунок - копия.png` | 640 × 545 | c60d9a5e476bb9b7 | Detail drawing confirms 33nF / 5k6 / 33nF and b25k control |

The two files in the latest email are not new corrected October 2018 Vero images. They are byte-for-byte identical to the earlier files already present in the 13:51 email. The cuts image is the early Rev.1 cuts image, not the October 2018 corrected cuts that Bajaman said fixed the bottom-six-row mirroring error.

## Electrical/source observations

- The layout image visibly still includes the historical 1M5 input resistor. This conflicts with Bajaman's later explicit statement that 1M5 is omitted in the finished pedal/corrected layout.
- The separate detail drawing confirms the 33nF / 5k6 / 33nF network and b25k control detail.
- The cuts image is a 19-column A–Z strip map with cuts visible in the early pattern; because it is the old image, it must not be used as the final physical authority.
- The earlier email also contains a prototype gutshot and the same early schematic/stripboard assets. It does not contain a demonstrably later October 2018 corrected Vero pair.
- The latest email therefore verifies receipt of attachments, but does not close the missing corrected-layout source gap.

## Engineering decision

Do not fabricate from the two latest attachments as though they were the corrected October 2018 revision. Preserve them as historical source evidence. Keep the 5k6 correction in the circuit specification; do not reinstate 1M5 simply because it appears on the old layout image.

## Next action

Obtain the actual October 2018 corrected Vero layout and cuts images from the forum attachment post (or a new email containing those exact later images). Then compare dimensions, pixel content, row orientation and bottom six rows before using them to derive any physical copper or component coordinates.

No electrical netlist, routed KiCad PCB, Gerbers, or fabrication PDFs are claimed by this verification checkpoint.
