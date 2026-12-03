# GE 6L6-GC G2 graph digitization protocol — R0.1

## Primary source

General Electric 6L6-GC, ET-T1515A, revision 3-59:
https://www.r-type.org/pdfs/6l6gc.pdf

The source contains nine numbered pages. The PDF zero-based page indices for the three target pages are 3 (printed page 4), 5 (printed page 6), and 6 (printed page 7).

## Target traces and axes

| Printed page | Drawing | Target graph | Target curve | X axis | G2-current axis |
|---|---|---|---|---|---|
| 4 | K-55611-TD58-2 | upper AVERAGE PLATE CHARACTERISTICS panel | dashed Ic2 @ Ec1 = 0 VOLTS | Va 0–700 V | right axis 0–50 mA; Ec2=250 V |
| 6 | K-55611-TD58-7 | lower AVERAGE SCREEN CHARACTERISTICS panel | individual Ec2 family, Ec1=0 V | Va 0–700 V | left axis 0–50 mA; Ec2=50…400 V |
| 7 | K-55611-TD58-9 | lower AVERAGE PLATE CHARACTERISTICS panel | dashed Ic2 @ Ec1 = 0 VOLTS | Va 0–700 V | right axis 0–100 mA; Ec2=400 V |

Page 4 and page 7 are plate-characteristic charts with two current axes. Do not digitize the solid plate-current family or a dashed Ic2 family at a nonzero Ec1 value. Page 6 is the direct screen-characteristic chart and has a separate curve for each Ec2 value.

## Required acquisition record

For each printed page, retain:
- the original PDF URL and printed page number;
- a high-resolution raster exported from that page (do not use a browser thumbnail as a substitute for the retained source raster);
- raster width, height, and SHA-256;
- separate x- and y-axis calibration landmarks measured on that raster;
- every selected point's raw x/y pixel coordinate;
- point-pick uncertainty in pixels and a trace-width/ambiguity note;
- the operator/status and any rejected or occluded points.

Never reuse pixel calibration between pages. Page 7 has a different y-axis range (0–100 mA), and page 4/7 use the right-hand screen-current axis.

## Calibration convention

The conversion utility uses two pixel landmarks per axis:
- `pixel_at_min` maps to `value_min`;
- `pixel_at_max` maps to `value_max`.

For the horizontal axis, the pixel coordinate normally increases with Va. For the vertical axis, image y normally increases downward, so `pixel_at_min` should be the lower graph baseline (Ig2=0) and `pixel_at_max` the upper tick corresponding to the maximum current. Confirm this from the actual raster; do not assume crop coordinates.

Pixel-placement uncertainty is propagated linearly into a pixel-only Va and Ig2 uncertainty. Axis landmark/calibration uncertainty and trace thickness are deliberately not silently combined; they must be assessed separately.

## Numeric cross-checks

- Compare page 4 only with the page-6 Ec2=250 V curve.
- Compare page 7 only with the page-6 Ec2=400 V curve.
- Compare only over the common Va range and use the actual page-specific calibration.
- Keep the 48-point page-6 R0.1 manual grid as provisional historical data; do not overwrite it with newly picked data.
- No fit, no change to canonical `models/6l6gc.inc` or `KG2`, and no experimental model promotion until point-level review and source-internal consistency checks are complete.

## Status

- Source-page / panel identification: visually checked against PDF page renders.
- Raw high-resolution raster files: NOT YET RETAINED IN REPOSITORY.
- Raw pixel-coordinate picks: NOT YET AVAILABLE.
- Calibrated re-digitization: OPEN.
- Page-4/page-7 numeric cross-checks: OPEN.
