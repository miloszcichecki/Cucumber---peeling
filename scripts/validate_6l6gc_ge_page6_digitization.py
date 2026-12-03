#!/usr/bin/env python3
"""Validate the provisional GE ET-T1515A page-6 G2 digitization.

Checks data integrity, monotonic structure, and a first-order residual screen
against the unchanged canonical G2 equation. It does not certify physical
accuracy, treat graph-reading bounds as Gaussian standard deviations, or fit
and change the canonical 6L6GC model.
"""
import csv
import math
import sys
from pathlib import Path

MODEL_IG2_MA = {
    50: 1.090454,
    100: 3.084268,
    150: 5.666163,
    200: 8.723628,
    250: 12.191641,
    300: 16.026329,
    350: 20.195483,
    400: 24.674147,
}
VA_GRID = [100, 200, 300, 400, 500, 600]
EC2_GRID = list(MODEL_IG2_MA)
EXPECTED = {(va, ec2) for va in VA_GRID for ec2 in EC2_GRID}


def gradient(values):
    """First-order finite differences on the uniform Va grid, mA/V."""
    result = []
    for i in range(len(VA_GRID)):
        if i == 0:
            slope = (values[1] - values[0]) / (VA_GRID[1] - VA_GRID[0])
        elif i == len(VA_GRID) - 1:
            slope = (values[-1] - values[-2]) / (VA_GRID[-1] - VA_GRID[-2])
        else:
            slope = (values[i + 1] - values[i - 1]) / (VA_GRID[i + 1] - VA_GRID[i - 1])
        result.append(slope)
    return result


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
        "sources/AB763_6L6GC_GE_ETT1515A_PAGE6_G2_DIGITIZATION_R0.1.csv"
    )
    rows = {}
    with path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            key = (int(row["Va_V"]), int(row["Ec2_V"]))
            if key in rows:
                raise SystemExit(f"FAIL duplicate point: {key}")
            rows[key] = row

    if set(rows) != EXPECTED:
        missing = sorted(EXPECTED - set(rows))
        extra = sorted(set(rows) - set(EXPECTED))
        raise SystemExit(f"FAIL grid mismatch; missing={missing}, extra={extra}")

    values = {}
    residuals = []
    effective_uncertainties = []
    normalized = []
    point_locations = []
    for ec2 in EC2_GRID:
        curve = []
        current_uncertainties = []
        va_uncertainties = []
        for va in VA_GRID:
            row = rows[(va, ec2)]
            value = float(row["Ig2_GE_mA"])
            uncertainty = float(row["reading_uncertainty_mA"])
            va_uncertainty = float(row["Va_reading_uncertainty_V"])
            if not all(math.isfinite(x) for x in (value, uncertainty, va_uncertainty)):
                raise SystemExit(f"FAIL non-finite value at Va={va}, Ec2={ec2}")
            if not (0 <= value <= 50 and uncertainty > 0 and va_uncertainty > 0):
                raise SystemExit(f"FAIL invalid current/uncertainty at Va={va}, Ec2={ec2}")
            values[(va, ec2)] = value
            curve.append(value)
            current_uncertainties.append(uncertainty)
            va_uncertainties.append(va_uncertainty)

        slopes = gradient(curve)
        for i, va in enumerate(VA_GRID):
            model_minus_graph = MODEL_IG2_MA[ec2] - curve[i]
            # First-order propagation of the stated horizontal placement bound.
            # This is a screening scale, not a statistical 1-sigma uncertainty.
            u_eff = math.hypot(
                current_uncertainties[i], slopes[i] * va_uncertainties[i]
            )
            residuals.append(model_minus_graph)
            effective_uncertainties.append(u_eff)
            normalized.append(model_minus_graph / u_eff)
            point_locations.append((va, ec2))

    # At fixed Va, screen current must increase with Ec2 in this graph.
    for va in VA_GRID:
        series = [values[(va, ec2)] for ec2 in EC2_GRID]
        if any(b <= a for a, b in zip(series, series[1:])):
            raise SystemExit(f"FAIL non-increasing Ig2(Ec2) at Va={va} V")

    # At fixed Ec2, this family should fall with increasing plate voltage.
    for ec2 in EC2_GRID:
        series = [values[(va, ec2)] for va in VA_GRID]
        if any(b > a for a, b in zip(series, series[1:])):
            raise SystemExit(f"FAIL unexpected rising Ig2(Va) at Ec2={ec2} V")

    mean = sum(residuals) / len(residuals)
    rms = math.sqrt(sum(x*x for x in residuals) / len(residuals))
    weight_sum = sum(1 / (u*u) for u in effective_uncertainties)
    weighted_mean = sum(r / (u*u) for r, u in zip(residuals, effective_uncertainties)) / weight_sum
    weighted_rms = math.sqrt(
        sum((r*r) / (u*u) for r, u in zip(residuals, effective_uncertainties)) / weight_sum
    )
    worst = max(range(len(normalized)), key=lambda i: abs(normalized[i]))
    worst_va, worst_ec2 = point_locations[worst]

    print("PASS: 48 unique GE page-6 points; grid and monotonicity checks passed")
    print("Residual = canonical model minus provisional GE graph read")
    print(f"n={len(residuals)}; mean={mean:.3f} mA; RMS={rms:.3f} mA")
    print(f"first-order Va-propagated screening scale: {min(effective_uncertainties):.3f}..{max(effective_uncertainties):.3f} mA")
    print(f"screening weighted mean={weighted_mean:.3f} mA; weighted RMS={weighted_rms:.3f} mA")
    print(f"largest |residual|/u_eff={abs(normalized[worst]):.2f} at Va={worst_va} V, Ec2={worst_ec2} V")
    print("NOTE: uncertainty bounds are not assumed Gaussian; no statistical pass/fail or physical-model acceptance is implied.")
    print("NOTE: canonical models/6l6gc.inc and KG2 remain unchanged.")


if __name__ == "__main__":
    main()
