#!/usr/bin/env python3
"""Convert GE graph picks (raw raster pixels) to calibrated electrical values.

Each source page has its own calibration JSON. Pixel y increases downward.
This tool deliberately does not infer trace points or raster dimensions.
"""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

REQUIRED_CAL = {
    "source_pdf_url", "source_page", "drawing", "graph", "curve",
    "raster_file", "raster_sha256", "raster_width_px", "raster_height_px",
    "x_axis", "y_axis",
}
REQUIRED_POINT = {"point_id", "x_px", "y_px", "reading_uncertainty_x_px",
                  "reading_uncertainty_y_px", "status"}


def finite_number(value, name):
    try:
        result = float(value)
    except (TypeError, ValueError):
        raise ValueError(f"{name} must be numeric")
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite")
    return result


def axis_value(pixel, axis, name):
    p0 = finite_number(axis["pixel_at_min"], f"{name}.pixel_at_min")
    p1 = finite_number(axis["pixel_at_max"], f"{name}.pixel_at_max")
    v0 = finite_number(axis["value_min"], f"{name}.value_min")
    v1 = finite_number(axis["value_max"], f"{name}.value_max")
    if p0 == p1:
        raise ValueError(f"{name}: calibration pixels must differ")
    return v0 + (pixel - p0) * (v1 - v0) / (p1 - p0)


def load_calibration(path):
    cal = json.loads(Path(path).read_text(encoding="utf-8"))
    missing = REQUIRED_CAL - set(cal)
    if missing:
        raise ValueError(f"calibration missing keys: {sorted(missing)}")
    if not isinstance(cal["source_page"], int) or cal["source_page"] not in (4, 6, 7):
        raise ValueError("source_page must be one of 4, 6, 7")
    width = int(cal["raster_width_px"])
    height = int(cal["raster_height_px"])
    if width <= 0 or height <= 0:
        raise ValueError("raster dimensions must be positive")
    digest = str(cal["raster_sha256"]).lower()
    if len(digest) != 64 or any(c not in "0123456789abcdef" for c in digest):
        raise ValueError("raster_sha256 must be a 64-character SHA-256 hex digest")
    raster = Path(cal["raster_file"])
    if not raster.is_file():
        raise ValueError(f"raster file not found: {raster}")
    actual = hashlib.sha256(raster.read_bytes()).hexdigest()
    if actual != digest:
        raise ValueError("raster SHA-256 does not match calibration metadata")
    return cal


def convert(cal, points_path):
    output = []
    seen = set()
    with Path(points_path).open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        missing = REQUIRED_POINT - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"point CSV missing columns: {sorted(missing)}")
        for row in reader:
            pid = row["point_id"].strip()
            if not pid or pid in seen:
                raise ValueError(f"empty or duplicate point_id: {pid!r}")
            seen.add(pid)
            x = finite_number(row["x_px"], "x_px")
            y = finite_number(row["y_px"], "y_px")
            ux = finite_number(row["reading_uncertainty_x_px"], "reading_uncertainty_x_px")
            uy = finite_number(row["reading_uncertainty_y_px"], "reading_uncertainty_y_px")
            if ux < 0 or uy < 0:
                raise ValueError("pixel uncertainties cannot be negative")
            if not (0 <= x < int(cal["raster_width_px"]) and 0 <= y < int(cal["raster_height_px"])):
                raise ValueError(f"{pid}: pixel coordinate outside raster")
            va = axis_value(x, cal["x_axis"], "x_axis")
            ig2 = axis_value(y, cal["y_axis"], "y_axis")
            dva_dx = (float(cal["x_axis"]["value_max"]) - float(cal["x_axis"]["value_min"])) / (
                float(cal["x_axis"]["pixel_at_max"]) - float(cal["x_axis"]["pixel_at_min"]))
            dig2_dy = (float(cal["y_axis"]["value_max"]) - float(cal["y_axis"]["value_min"])) / (
                float(cal["y_axis"]["pixel_at_max"]) - float(cal["y_axis"]["pixel_at_min"]))
            output.append({
                "source_page": cal["source_page"], "drawing": cal["drawing"],
                "graph": cal["graph"], "curve": cal["curve"],
                "point_id": pid, "x_px": f"{x:.3f}", "y_px": f"{y:.3f}",
                "Va_V": f"{va:.4f}", "Ig2_mA": f"{ig2:.4f}",
                "u_Va_pixel_only_V": f"{abs(dva_dx) * ux:.4f}",
                "u_Ig2_pixel_only_mA": f"{abs(dig2_dy) * uy:.4f}",
                "status": row["status"].strip(),
                "raster_sha256": cal["raster_sha256"],
            })
    if not output:
        raise ValueError("no point rows supplied")
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--calibration", required=True, help="page-specific calibration JSON")
    parser.add_argument("--points", required=True, help="raw point-pick CSV")
    parser.add_argument("--output", required=True, help="calibrated output CSV")
    args = parser.parse_args()
    cal = load_calibration(args.calibration)
    rows = convert(cal, args.points)
    fields = list(rows[0])
    with Path(args.output).open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(f"PASS: converted {len(rows)} raw pixel picks from GE page {cal['source_page']}")
    print("NOTE: uncertainty columns include pixel-placement contribution only; axis calibration and trace-width terms remain separate.")


if __name__ == "__main__":
    main()
