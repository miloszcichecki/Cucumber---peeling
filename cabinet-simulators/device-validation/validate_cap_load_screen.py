#!/usr/bin/env python3
"""Check HF gain peaking and report the TI cascade's split-rail quiescent current."""
from pathlib import Path
import math,re,sys

log=Path(sys.argv[1]).read_text(encoding="utf-8",errors="replace")
bad=re.search(r"(?im)(Error:|Fatal error|unknown device|no such vector|singular matrix|Timestep too small)",log)
if bad: raise SystemExit("FAIL: ngspice reported "+bad.group(0))
def meas(name):
    m=re.search(rf"(?im)^\s*{name}\s*=\s*([0-9.eE+-]+)",log)
    if not m: raise SystemExit(f"FAIL: missing measurement {name}")
    x=float(m.group(1))
    if not math.isfinite(x) or x<=0: raise SystemExit(f"FAIL: invalid measurement {name}={x}")
    return x
for label,prefix in (("Twin","TW"),("Bassman","BASS")):
    ref=meas(prefix+"_100K")
    peak=meas(prefix+"_HF_MAX")
    db=20*math.log10(peak/ref)
    print(f"{label}: max output gain from 100 kHz to 100 MHz relative to 100 kHz = {db:+.3f} dB")
    if db>1.0:
        raise SystemExit(f"FAIL: {label} shows >1 dB HF peaking with external capacitive load")
# ngspice reports current into the positive terminal of each voltage source.
for source in ("vccp","vccn"):
    m=re.search(rf"(?im)^\s*i\({source}\)\s*=\s*([0-9.eE+-]+)",log)
    if not m:
        raise SystemExit(f"FAIL: missing OP supply current i({source})")
    current=abs(float(m.group(1)))*1000.0
    if not math.isfinite(current) or current<=0:
        raise SystemExit(f"FAIL: invalid OP supply current i({source})")
    print(f"Supply rail {source.upper()}: {current:.3f} mA magnitude")
print("PASS: no >1 dB high-frequency output peaking in the tested capacitive-load case.")
print("LIMIT: full-cascade capacitive-load screen, not direct loop-gain/phase-margin measurement; current is this macro-model's OP estimate.")
