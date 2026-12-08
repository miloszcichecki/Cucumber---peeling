#!/usr/bin/env python3
"""Strict production gate for MAINBOARD R0.3: no unconnected pads or loose-wire jumpers."""
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
DRC = os.path.join(ROOT, "MAINBOARD_4SLOT_PLACEMENT_DRC_R0.3.txt")

if not os.path.isfile(DRC):
    raise SystemExit("FAIL: missing KiCad DRC report: " + DRC)

with open(DRC, encoding="utf-8", errors="replace") as f:
    drc = f.read()

if "** Found 0 DRC violations **" not in drc:
    raise SystemExit("FAIL: MAINBOARD has KiCad DRC geometry/electrical violations")

footprint_match = re.search(r"\*\* Found (\d+) Footprint errors \*\*", drc)
if not footprint_match or int(footprint_match.group(1)) != 0:
    raise SystemExit("FAIL: MAINBOARD has footprint errors or missing footprint-error summary")

match = re.search(r"\*\* Found (\d+) unconnected pads \*\*", drc)
if not match:
    raise SystemExit("FAIL: DRC report has no unconnected-pad summary")

unconnected = int(match.group(1))
pair_count = drc.count("[unconnected_items]: Missing connection between items")
if unconnected != 0 or pair_count != 0:
    raise SystemExit(
        "FAIL: MAINBOARD is not production-ready: %d unconnected pads / %d open pairs. "
        "Loose insulated wire proposals do not count as PCB connectivity."
        % (unconnected, pair_count)
    )

print("PASS: zero KiCad DRC violations.")
print("PASS: zero unconnected pads and zero open net pairs.")
print("PASS: no loose-wire jumper workaround is accepted by the production gate.")
