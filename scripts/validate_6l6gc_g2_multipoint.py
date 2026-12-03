#!/usr/bin/env python3
"""Characterize the 6L6GC model at four independent RCA DATA 1 points.

This is a diagnostic, not a fitting gate: it exits successfully when ngspice
runs and all values are captured, while reporting whether the model meets the
10% multi-point current target. The fitted 250/250/-14 anchor is not treated
as independent validation.
"""
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parents[1]
out = root / "artifacts" / "6l6gc-g2-multipoint"
out.mkdir(parents=True, exist_ok=True)
p = subprocess.run(
    ["ngspice", "-b", "tests/AB763_6L6GC_G2_MULTIPOINT_R0.1.cir"],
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

points = [
    ("P1", 200, 200, -11.5, 52.0, 3.5),
    ("P2", 250, 250, -14.0, 72.0, 5.0),
    ("P3", 300, 200, -12.5, 48.0, 2.5),
    ("P4", 350, 250, -18.0, 54.0, 2.5),
]
lines = [
    "source=RCA 6L6-GC DATA 1 (8-60), Fixed-Bias Operation",
    "diagnostic_status=COMPLETE",
    "acceptance_target_percent=10.0",
    "point,Va_V,Vg2_V,Vg1_V,Ia_catalog_mA,Ia_model_mA,Ia_error_percent,Ig2_catalog_mA,Ig2_model_mA,Ig2_error_percent",
]
failed = []
for i, (name, va, vg2, vg1, ia_ref, ig2_ref) in enumerate(points, 1):
    ia = value(f"ip{i}_ma")
    ig2 = value(f"ig2{i}_ma")
    ia_err = 100.0 * (ia / ia_ref - 1.0)
    ig2_err = 100.0 * (ig2 / ig2_ref - 1.0)
    lines.append(
        f"{name},{va},{vg2},{vg1},{ia_ref:.3f},{ia:.6f},{ia_err:.3f},"
        f"{ig2_ref:.3f},{ig2:.6f},{ig2_err:.3f}"
    )
    if abs(ia_err) > 10 or abs(ig2_err) > 10:
        failed.append(name)

if "ngspice-45.2 done" not in p.stdout:
    raise SystemExit("ngspice-45.2 completion marker missing")
lines.append("multi_point_fit_status=" + ("PASS" if not failed else "FAIL"))
lines.append("out_of_tolerance_points=" + (",".join(failed) if failed else "none"))
(out / "summary.csv").write_text("\\n".join(lines) + "\\n")
(out / "disposition.txt").write_text(
    "The run completed and values were captured.\\n"
    "A FAIL is a model-validity finding, not a solver failure.\\n"
    "Do not retune the model to force agreement without a documented fit procedure.\\n"
    + "Out-of-tolerance points: " + (",".join(failed) if failed else "none") + "\\n"
)
print("DIAGNOSTIC COMPLETE; multi-point fit " + ("PASS" if not failed else "FAIL: " + ", ".join(failed)))
