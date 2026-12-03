# GE ET-T1515A G2 cross-page source audit — R0.1

Date: 2026-12-03
Branch: main
Source: General Electric 6L6-GC, ET-T1515A, revision 3-59
Source PDF: https://frank.pocnet.net/sheets/093/6/6L6GC.pdf

## Purpose

Record the visual source mapping for the independent GE cross-checks identified after the page-6 provisional 48-point G2 extraction. This is a source-structure audit only. It adds no digitized numeric points and does not change the page-6 CSV, the canonical 6L6GC model, or any R0.7/R0.8 deck.

## Page-specific graph mapping

| PDF page | Drawing | Graph / panel | Screen-voltage condition | Screen-current axis |
|---|---|---|---:|---:|
| 4 | K-55611-TD58-2 | Upper AVERAGE PLATE CHARACTERISTICS panel; dashed screen-current family on right axis | Ec2 = 250 V | 0–50 mA |
| 6 | K-55611-TD58-7 | Lower AVERAGE SCREEN CHARACTERISTICS panel | Ec1 = 0 V; Ec2 family labelled on curves | 0–50 mA |
| 7 | K-55611-TD58-9 | Lower AVERAGE PLATE CHARACTERISTICS panel; dashed screen-current family on right axis | Ec2 = 400 V | 0–100 mA |

The page-4 and page-7 panels are not interchangeable with page 6: they are different plate-characteristic panels with a separate right-hand screen-current scale and multiple control-grid curves. The cross-check must select the dashed `Ic2 @ Ec1 = 0 VOLTS` curve, not a neighbouring positive- or negative-grid curve.

## Calibration and comparison rules

1. Calibrate each page independently. Do not transfer pixel-to-voltage or pixel-to-current coefficients between pages.
2. Store the source page, drawing identifier, graph panel, raster dimensions, axis calibration landmarks, and raw `(x_px, y_px)` for every picked point.
3. For page 4, extract only the `Ec1 = 0 V` screen-current curve at `Ec2 = 250 V`.
4. For page 7, extract only the `Ec1 = 0 V` screen-current curve at `Ec2 = 400 V`.
5. Compare these two independent curves only against the corresponding page-6 curves at `Ec2 = 250 V` and `Ec2 = 400 V`, respectively, over the common plate-voltage interval.
6. Keep curve-trace uncertainty, axis-calibration uncertainty, and raster/pixel placement uncertainty as separate fields until their combination rule is justified.
7. Do not treat the page-4/page-7 curves as a second independent manufacturer or production sample: all three pages belong to the same GE document and drawing date.

## Visual inspection findings

- Page 4 contains the `Ec2 = 250 VOLTS` plate-characteristics panel; the right axis is screen current in milliamperes. The relevant comparison trace is the dashed `Ic2 @ Ec1 = 0 VOLTS` trace.
- Page 7 contains the `Ec2 = 400 VOLTS` lower plate-characteristics panel; its right axis is screen current in milliamperes with a different 0–100 mA scale. Again, the relevant trace is the dashed `Ic2 @ Ec1 = 0 VOLTS` trace.
- Page 6 remains the direct screen-characteristics family and the source of the existing provisional 48-point grid.

## Current limitation

The PDF pages have been visually inspected, but a retained high-resolution raster and machine-readable raw pixel coordinates have not yet been added to the repository. Therefore no new point values, page-to-page residuals, or revised uncertainty bounds are claimed here. The runtime retrieval of the source PDF for local rasterization was unavailable during this pass; do not substitute approximate coordinates inferred from the rendered page preview.

## Disposition

- Source-page / panel identification: VISUALLY INSPECTED.
- Correct cross-page curve selection: DEFINED (`Ec1 = 0 V`).
- Independent page calibrations: REQUIRED / OPEN.
- Raw pixel-coordinate re-digitization: OPEN.
- Numeric page-4 and page-7 cross-checks: OPEN.
- Page-6 provisional 48-point data and R0.2 residual screen: UNCHANGED.
- Canonical `models/6l6gc.inc`, `KG2`, and canonical R0.7/R0.8 data: UNCHANGED.

## Next action

Acquire and retain a high-resolution raster of PDF pages 4, 6, and 7, then digitize the three page-specific curves with separate axis calibrations and raw pixel-coordinate provenance. Run page-to-page consistency checks before any experimental coupled-current model branch is created.
