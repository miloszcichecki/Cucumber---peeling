#!/usr/bin/env python3
"""Check whether the imported 6L6GC G2 branch responds to plate voltage."""
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parents[1]
out = root / "artifacts" / "6l6gc-g2-va-independence"
out.mkdir(parents=True, exist_ok=True)
p = subprocess.run(
    ["ngspice", "-b", "tests/AB763_6L6GC_G2_VA_INDEPENDENCE_R0.1.cir"],
    cwd=root, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT
)
(out / "ngspice.log").write_text(p.stdout)
if p.returncode:
    raise SystemExit(p.stdout)

def value(name):
    match = re.search(rf"(?im)^\\s*{name}\\s*=\\s*([-+0-9.eE]+)", p.stdout)
    if not match:
        raise SystemExit(f"Missing {name} in ngspice output\\n{p.stdout}")
    return float(match.group(1))

vas = [100, 200, 300, 400, 500]
values = [value(f"ig2_{va}_ma") for va in vas]
reference = values[0]
rows = ["Va_V,Vg2_V,Vg1_V,Ig2_mA,delta_from_100V_percent"]
for va, current in zip(vas, values):
    delta = 100.0 * (current / reference - 1.0)
    rows.append(f"{va},250,-14,{current:.9f},{delta:.9f}")
spread = max(values) - min(values)
spread_percent = 100.0 * spread / abs(reference)
if "ngspice-45.2 done" not in p.stdout:
    raise SystemExit("ngspice-45.2 completion marker missing")
status = "PLATE_INDEPENDENT" if spread_percent < 0.001 else "PLATE_DEPENDENT"
rows.extend([f"spread_mA={spread:.9f}", f"spread_percent={spread_percent:.9f}", f"structural_result={status}"])
(out / "summary.csv").write_text("\\n".join(rows) + "\\n")
(out / "disposition.txt").write_text(
    "This is a structural model diagnostic, not a physical-tube validation.\\n"
    f"At fixed Vg2=250V and Vg1=-14V, changing Va from 100V to 500V changed Ig2 by {spread_percent:.9f}%.\\n"
    f"Result: {status}.\\n"
)
print(f"G2 Va-dependence diagnostic: {status}; spread={spread_percent:.9f}%")
