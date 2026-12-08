# BASSMAN 5F6-A ENCLOSURE EVIDENCE AUDIT R0.1

Date: 2026-12-07
Starting restore point: R3.25 (commit 41c09e5839d41d30adb51c3eafcf2f5a3a1029a2)

## Scope
Only the Tweed Fender Bassman 5F6-A 4x10 cabinet using the project's Jensen P10R target. This is an evidence audit of the enclosure model, not a finished acoustic validation. No microphones, room response, ambience, reverb, selector or buffer.

## Primary historical evidence
1. Fender's own Bassman history identifies the 1952 TV-front 1x15 Bassman as the first Fender closed-back cabinet and explicitly attributes its two large round ports to bass response. The article then describes the narrow-panel 4x10 Bassman beginning with 5D6 in 1954 and its evolution through 5F6-A (1958-1960), but does not state that the later 5F6-A 4x10 used those two ports. Therefore the 1952 1x15 port description cannot be transferred to the 5F6-A 4x10 as historical fact.
2. Fender identifies the 5F6-A as the final narrow-panel tweed 4x10 variant and confirms the 4x10 configuration and P10Q stock speaker reference. The project's P10R target remains an intentional speaker variant and is not changed by this enclosure audit.
3. Narrow-panel Bassman replacement cabinet documentation gives nominal external dimensions around 23 x 22.5 x 10.5 inches (vendors vary by fractions of an inch). This is useful as a dimensional envelope, not a factory acoustic drawing.

## Geometry sanity check
Using the commonly documented 23 x 22.5 x 10.5 inch external envelope and an illustrative 0.75 inch wall thickness:
- Internal rectangular envelope before subtracting baffle, speakers, chassis and braces: 21.5 x 21.0 x 9.0 inches.
- This is approximately 66.6 litres gross internal envelope.
- The previous model's 75.4 litres NET volume exceeds this approximate gross internal envelope and is therefore geometrically inconsistent with this cabinet envelope. It cannot be retained as a physical 5F6-A enclosure parameter.
- The previous 75.4 L / Fb 80 Hz / QL 7 vented model and its predicted +9.64 dB peak near 169 Hz are withdrawn from the historical 5F6-A reference target. Preserve them only as a separate exploratory vented-box experiment, not as the Bassman cabinet model.

## Current engineering disposition
- Do not claim a factory bass-reflex/ported 5F6-A 4x10 cabinet based on the 1952 TV-front 1x15 evidence.
- Do not claim an exact sealed-box model yet either: the available public evidence in this audit does not provide a dimensioned factory rear-panel drawing, exact rear aperture, or verified net acoustic volume for the 5F6-A.
- The 5F6-A enclosure must next be parameterized from a verified rear-panel construction reference or treated explicitly as an uncertain partially-closed combo enclosure. Use the actual external dimensions as a hard upper bound; subtract baffle, four P10R driver displacement, chassis intrusion and bracing before assigning net air volume.
- Until that evidence exists, keep the Bassman LF enclosure response marked OPEN / NOT FROZEN. Do not silently substitute a generic sealed box or bass-reflex alignment.

## Twin Reverb cross-scope note
No Twin Reverb model changes are made in this report. Its 2x12 open/semi-open C12N model remains separate.

## Sources
- Fender, “Going Low: The History of the Bassman”: https://www.fender.com/articles/parts-and-accessories/going-low-the-history-of-the-bassman
  Primary source: the two ports are explicitly discussed for the 1952 TV-front 1x15, while the subsequent text identifies the later 4x10 and 5F6-A history without attributing those ports to it.
- Mojotone, “Fender Narrow Panel Tweed Bassman”: https://mojotone.com/blogs/fender-field-guide/fender-narrow-panel-tweed-bassman
  Replacement-cabinet reference for approximate external dimensions and 4x10 configuration.
- Guitar Cabinets Direct, “Narrow Panel Tweed Bassman Cabinet”: https://guitarcabinetsdirect.com/cabinets/tweed-bassman/
  Independent replacement-cabinet construction reference: solid pine shell, Baltic birch baffle and removable rear panels.
- The Music Emporium, 1960 Fender 5F6-A listing: https://themusicemporium.com/products/fender-5f6a-bassman-1960
  Example-specific evidence of a vintage 5F6-A with original cabinet/back panels and later-added ports; this demonstrates why ports seen on an individual example must be checked for originality rather than assumed factory standard.

## Conclusion
The previous 75.4 L vented Bassman enclosure is not physically supported and fails a simple dimensional bound. The Bassman LF model remains OPEN pending rear-panel geometry and net-volume evidence. This is a deliberate correction before BOM/PCB freeze, not a finished cabinet.
