#!/usr/bin/env python3
"""Smoke-test parser and basic behavior of the historical single-channel TLE2074 model."""
from pathlib import Path
import math, re, sys
s = Path(sys.argv[1]).read_text(errors="replace")
bad = re.search(r"(?im)(^|\s)(Error:|Fatal error|unknown device|no such vector|cannot open|singular matrix|Timestep too small)", s)
if bad:
    raise SystemExit("FAIL: ngspice reported an error while loading/running the archival model")
def val(name):
    m = re.search(rf"(?im)^\s*{re.escape(name)}\s*=\s*([0-9.eE+-]+)", s)
    if not m:
        raise SystemExit(f"FAIL: missing measurement {name}")
    x = float(m.group(1))
    if not math.isfinite(x):
        raise SystemExit(f"FAIL: non-finite {name}")
    return x
for n in ("GAIN_1K", "GAIN_10K", "GAIN_100K", "OUT_MAX", "OUT_MIN"):
    print(f"{n}={val(n):.7g}")
g = val("GAIN_1K")
if not 0.90 <= g <= 1.10:
    raise SystemExit(f"FAIL: follower gain at 1 kHz outside 0.90..1.10 ({g})")
if val("OUT_MAX") < 0.5 or val("OUT_MIN") > -0.5:
    raise SystemExit("FAIL: transient follower did not produce expected bipolar output")
if "No. of Data Rows :" not in s:
    raise SystemExit("FAIL: no completed AC data sweep")
print("PASS: archival PARTS 4.03 TLE2074 single-channel model loads and passes basic follower smoke test.")
print("LIMIT: this is not a full amplifier, package-crosstalk, THD or hardware validation.")
