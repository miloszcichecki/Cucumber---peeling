#!/usr/bin/env python3
"""Run ngspice integrated-noise analysis on the two physical SM57 op-amp candidates."""
from pathlib import Path
import math
import os
import re
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
DECKS = {
    "TLE2074AIN": HERE / "SM57_ACTIVE_MFB_TLE2074_TI_SLOJ114_R0.1.cir",
    "OPA1656": HERE / "SM57_ACTIVE_MFB_OPA1656_CANDIDATE_R0.1.cir",
}
NGSPICE = os.environ.get("NGSPICE", "ngspice")

def run_noise(label, source):
    text = source.read_text()
    start = text.index(".control")
    end = text.index(".endc", start) + len(".endc")
    control = """.control
set noaskquit
op
noise v(OUT) VSRC dec 100 20 20000
* ngspice stores integrated totals in noise2, not the spectral plot noise1.
setplot noise2
print onoise_total
print inoise_total
.endc"""
    deck = text[:start] + control + text[end:]
    fd, name = tempfile.mkstemp(prefix=f"sm57_noise_{label}_", suffix=".cir", dir=HERE)
    os.close(fd)
    path = Path(name)
    try:
        path.write_text(deck)
        result = subprocess.run([NGSPICE, "-b", str(path)], cwd=HERE,
                                text=True, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, timeout=120)
        if result.returncode:
            raise RuntimeError(f"{label}: ngspice exit {result.returncode}\n{result.stdout[-5000:]}")
        values = {}
        for key in ("onoise_total", "inoise_total"):
            match = re.search(rf"(?im)^\s*{key}\s*=\s*([-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[-+]?\d+)?)", result.stdout)
            if not match:
                raise RuntimeError(f"{label}: {key} missing from noise output\n{result.stdout[-5000:]}")
            values[key] = float(match.group(1))
            if not math.isfinite(values[key]) or values[key] <= 0:
                raise RuntimeError(f"{label}: invalid {key}={values[key]}")
        return values
    finally:
        path.unlink(missing_ok=True)

results = {}
for label, deck in DECKS.items():
    results[label] = run_noise(label, deck)
    print(f"{label}: integrated output noise 20 Hz–20 kHz = {results[label]['onoise_total']*1e6:.4f} uVrms")
    print(f"{label}: input-referred noise 20 Hz–20 kHz = {results[label]['inoise_total']*1e6:.4f} uVrms")

ratio = results["TLE2074AIN"]["onoise_total"] / results["OPA1656"]["onoise_total"]
print(f"TLE2074AIN / OPA1656 integrated output-noise ratio = {ratio:.4f} ({20*math.log10(ratio):+.2f} dB)")
print("PASS: ngspice noise analysis completed for both physical macro-model cascades.")
print("NOTE: macro-model noise results are comparative estimates; verify against current datasheet noise data and hardware measurements.")
