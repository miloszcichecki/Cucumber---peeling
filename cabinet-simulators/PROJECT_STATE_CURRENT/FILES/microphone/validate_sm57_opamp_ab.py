#!/usr/bin/env python3
"""Compare physical SM57 MFB ngspice results for TLE2074 and OPA1656."""
from pathlib import Path
import re
import sys

FILES = {
    "TLE2074": Path("/tmp/sm57-tle2074.log"),
    "OPA1656": Path("/tmp/sm57-active-mfb.log"),
}
FREQUENCIES = (20, 100, 1000, 5360, 10513, 15000, 18000)
MEASUREMENT_SUFFIX = {20: "20", 100: "100", 1000: "1k", 5360: "5360", 10513: "10513", 15000: "15k", 18000: "18k"}
MAX_AC_DELTA_DB = 0.15
MAX_TRANSIENT_REL_DELTA = 0.05

def measurement(path: Path, name: str) -> float:
    if not path.is_file():
        raise SystemExit(f"FAIL: missing simulation log: {path}")
    data = path.read_text(errors="replace")
    pattern = rf"(?im)^\s*{re.escape(name)}\s*=\s*([-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[-+]?\d+)?)"
    match = re.search(pattern, data)
    if not match:
        raise SystemExit(f"FAIL: {name} not found in {path}")
    return float(match.group(1))

results = {}
for device, path in FILES.items():
    results[device] = {}
    for frequency in FREQUENCIES:
        results[device][frequency] = measurement(path, f"gain_{MEASUREMENT_SUFFIX[frequency]}")
    results[device]["vmax"] = measurement(path, "vout_max")
    results[device]["vmin"] = measurement(path, "vout_min")

print("SM57 physical op-amp A/B comparison (same +/-12 V, 310 ohm source, 100 kohm load, 100 mVpk / 1 kHz transient)")
failed = False
for frequency in FREQUENCIES:
    tle = results["TLE2074"][frequency]
    opa = results["OPA1656"][frequency]
    delta = opa - tle
    print(f"{frequency:>5} Hz: TLE2074={tle:+.4f} dB, OPA1656={opa:+.4f} dB, delta={delta:+.4f} dB")
    if abs(delta) > MAX_AC_DELTA_DB:
        failed = True

for key in ("vmax", "vmin"):
    tle = results["TLE2074"][key]
    opa = results["OPA1656"][key]
    scale = max(abs(tle), abs(opa), 1e-12)
    rel = abs(opa - tle) / scale
    print(f"{key.upper()}: TLE2074={tle:+.6f} V, OPA1656={opa:+.6f} V, relative delta={100*rel:.3f}%")
    if rel > MAX_TRANSIENT_REL_DELTA:
        failed = True

for device in FILES:
    if max(abs(results[device]["vmax"]), abs(results[device]["vmin"])) >= 11.0:
        print(f"FAIL: {device} transient output approaches +/-11 V rail")
        failed = True

if failed:
    raise SystemExit("FAIL: op-amp candidates differ beyond the defined regression limits")
print("PASS: TLE2074 and OPA1656 physical MFB candidates agree within 0.15 dB AC / 5% transient limits")
