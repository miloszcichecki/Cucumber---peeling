#!/usr/bin/env python3
"""Compare R0.3 ngspice full upper-band outputs with independent ideal equations.

This is a circuit-topology cross-check using ideal VCVS op amps. It does not
validate a physical op amp, rails, component tolerances, noise or hardware.
"""
from __future__ import annotations
import math
import re
import sys
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parent
LOG = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("artifacts/cab-fender/peq-r0.3.log")
ns = runpy.run_path(str(ROOT / "validate_peq_parallel_r01.py"))
lf = runpy.run_path(str(ROOT / "generate_lf_reference_targets.py"))
freqs = [40, 70, 100, 150, 200, 500, 1000, 1500, 2000, 3000, 4000, 6000, 8000, 10000]
text = LOG.read_text(errors="replace")

def measured(profile: str, f: int) -> float:
    name = f"{profile}_{f}HZ"
    m = re.search(rf"(?im)^\s*{re.escape(name)}\s*=\s*([0-9.eE+-]+)", text)
    if not m:
        raise SystemExit(f"FAIL: missing ngspice measurement {name}")
    value = float(m.group(1))
    if not math.isfinite(value) or value <= 0:
        raise SystemExit(f"FAIL: invalid ngspice magnitude {name}={value}")
    return value

# 0.20 dB allows the documented rounded LF component realization error;
# the independent LF gate separately enforces its tighter pointwise limits.
max_error = {"TWIN": 0.0, "BASS": 0.0}
for profile, key in (("TWIN", "TWIN"), ("BASS", "BASSMAN")):
    actual = [measured(profile, f) for f in freqs]
    ref_actual = actual[freqs.index(1000)]
    upper = [abs(ns["circuit_response"](f, ns["PROFILES"][key])) for f in freqs]
    lf_fn = lf["twin_response"] if key == "TWIN" else lf["bassman_response"]
    lf_ref = abs(lf_fn(1000.0))
    upper_ref = upper[freqs.index(1000)]
    # Full deck includes the independent LF network before the upper-band PEQ.
    ideal = [abs(lf_fn(f)) / lf_ref * upper[i] / upper_ref for i, f in enumerate(freqs)]
    ref_ideal = ideal[freqs.index(1000)]
    for f, a, i in zip(freqs, actual, ideal):
        err = 20.0 * math.log10((a / ref_actual) / (i / ref_ideal))
        max_error[profile] = max(max_error[profile], abs(err))
        print(f"{profile:4s} {f:5d} Hz: ngspice={20*math.log10(a/ref_actual):+8.3f} dB; "
              f"ideal={20*math.log10(i/ref_ideal):+8.3f} dB; delta={err:+.4f} dB")
    print(f"{profile}: max ngspice-vs-ideal delta = {max_error[profile]:.4f} dB")
    if max_error[profile] > 0.20:
        raise SystemExit(f"FAIL: {profile} exceeds 0.20 dB full-chain ngspice/ideal agreement gate")

if "No. of Data Rows : 301" not in text:
    raise SystemExit("FAIL: expected 301-point 20 Hz–20 kHz AC sweep not completed")
print("PASS: both independent full-band PEQ networks agree with analytical equations.")
print("LIMIT: ideal-op-amp topology check only; real-op-amp validation remains open.")
