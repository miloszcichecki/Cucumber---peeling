#!/usr/bin/env python3
"""Run and validate the isolated 6L6GC published current anchor."""
from pathlib import Path
import re, subprocess, sys
root=Path(__file__).resolve().parents[1]
out=Path("artifacts/6l6gc-anchor"); out.mkdir(parents=True,exist_ok=True)
log=out/"anchor.log"
p=subprocess.run(["ngspice","-b","tests/AB763_6L6GC_G2_ANCHOR_R0.1.cir"],cwd=root,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
log.write_text(p.stdout)
if p.returncode: raise SystemExit(p.stdout)
def value(name):
    m=re.search(rf"(?im)^\\s*{name}\\s*=\\s*([-+0-9.eE]+)",p.stdout)
    if not m: raise SystemExit(f"Missing {name} in ngspice output\\n{p.stdout}")
    return float(m.group(1))
ip=value("ip_ma"); ig2=value("ig2_ma")
(out/"summary.txt").write_text(f"plate_current_mA={ip:.6f}\\nscreen_current_mA={ig2:.6f}\\n")
if not (71.9 <= ip <= 72.1): raise SystemExit(f"Plate anchor out of tolerance: {ip} mA")
if not (4.9 <= ig2 <= 5.1): raise SystemExit(f"Screen anchor out of tolerance: {ig2} mA")
if "ngspice-45.2 done" not in p.stdout: raise SystemExit("ngspice completion marker missing")
print(f"PASS: plate={ip:.6f}mA, G2={ig2:.6f}mA; target 72mA/5mA")
