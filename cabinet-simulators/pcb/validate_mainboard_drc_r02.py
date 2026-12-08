#!/usr/bin/env python3
"""Gate MAINBOARD R0.2 DRC geometry and same-run direct jumper schedule."""
import csv
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
DRC = os.path.join(ROOT, "MAINBOARD_4SLOT_PLACEMENT_DRC_R0.2.txt")
CSV = os.path.join(ROOT, "MAINBOARD_WIRE_JUMPER_SCHEDULE_R0.2.csv")
REPORT = os.path.join(ROOT, "MAINBOARD_WIRE_JUMPER_SCHEDULE_REPORT_R0.2.txt")

for path in (DRC, CSV, REPORT):
    if not os.path.isfile(path):
        raise SystemExit("FAIL: missing same-run validation file: " + path)

with open(DRC, encoding="utf-8", errors="replace") as f:
    drc = f.read()
if "** Found 0 DRC violations **" not in drc:
    raise SystemExit("FAIL: MAINBOARD R0.2 has KiCad DRC geometry/electrical violations")

match = re.search(r"\*\* Found (\d+) unconnected pads \*\*", drc)
if not match:
    raise SystemExit("FAIL: DRC report has no unconnected-pad summary")
unconnected_pads = int(match.group(1))
pair_count = drc.count("[unconnected_items]: Missing connection between items")

with open(CSV, newline="", encoding="utf-8") as f:
    jumpers = list(csv.DictReader(f))
with open(REPORT, encoding="utf-8", errors="replace") as f:
    report = f.read()

unresolved = re.search(r"Unresolved(?:/non-pad pairs requiring separate review| pairs):\s*(\d+)", report)
if not unresolved:
    raise SystemExit("FAIL: jumper report has no unresolved-pair count")
unresolved_count = int(unresolved.group(1))
if unresolved_count != 0:
    raise SystemExit("FAIL: %d unconnected DRC pairs are not valid direct PTH-to-PTH jumper proposals" % unresolved_count)
if len(jumpers) != pair_count:
    raise SystemExit("FAIL: same-run jumper CSV has %d rows but DRC contains %d open pairs" % (len(jumpers), pair_count))

required = ("Designator", "Net", "From_Ref", "From_Pad", "To_Ref", "To_Pad",
            "Straight_Length_mm", "Cut_Length_mm", "From_Source", "To_Source", "Wire_Spec", "Installation")
for i, row in enumerate(jumpers, 1):
    if any(not row.get(k, "").strip() for k in required):
        raise SystemExit("FAIL: jumper row %d has missing required data" % i)
    if row["From_Ref"] == row["To_Ref"] and row["From_Pad"] == row["To_Pad"]:
        raise SystemExit("FAIL: jumper row %d has identical endpoints" % i)

print("PASS: 0 KiCad DRC violations.")
print("PASS: %d unconnected DRC pads are represented by %d direct jumper proposals; unresolved=%d." %
      (unconnected_pads, len(jumpers), unresolved_count))
print("NOTE: jumper proposals are not installed copper. Physical installation and continuity test remain mandatory.")
