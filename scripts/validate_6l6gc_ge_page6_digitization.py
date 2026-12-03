#!/usr/bin/env python3
"""Validate the provisional GE ET-T1515A page-6 G2 digitization grid.

This checks data completeness and monotonic structure; it does not certify
physical accuracy or fit/change the canonical 6L6GC model.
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
        extra = sorted(set(rows) - EXPECTED)
        raise SystemExit(f"FAIL grid mismatch; missing={missing}, extra={extra}")

    values = {}
    residuals = []
    for (va, ec2), row in rows.items():
        value = float(row["Ig2_GE_mA"])
        uncertainty = float(row["reading_uncertainty_mA"])
        if not (0 <= value <= 50 and uncertainty > 0):
            raise SystemExit(f"FAIL invalid current/uncertainty at {(va, ec2)}")
        values[(va, ec2)] = value
        residuals.append(MODEL_IG2_MA[ec2] - value)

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

    rms = math.sqrt(sum(x*x for x in residuals) / len(residuals))
    mean = sum(residuals) / len(residuals)
    print("PASS: 48 unique GE page-6 points; grid and monotonicity checks passed")
    print(f"Residuals are model minus provisional graph read; n={len(residuals)}")
    print(f"mean={mean:.3f} mA; RMS={rms:.3f} mA; "
          f"min={min(residuals):.3f} mA; max={max(residuals):.3f} mA")
    print("NOTE: this is a data-integrity check, not physical-model acceptance.")


if __name__ == "__main__":
    main()
