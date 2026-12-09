# BAJA CV30M1960A — Vero reference-pack generator

This branch adds a reproducible GitHub Actions job to generate a dimensioned
reference pack from the independently rechecked Rev.1 Vero cut-coordinate CSV.

The workflow creates copper-side SVG views (normal and toner-mirrored), 1:1 PDF
cut templates, a cut-coordinate CSV and a reference-only Excellon grid file.
The output is uploaded as a GitHub Actions artifact.

**Manufacturing status:** reference documentation only. This does not claim
electrical verification, routed copper, validated Gerbers or a fabrication-ready
PCB. The original component-lead and jumper crosswalk is still outstanding.
