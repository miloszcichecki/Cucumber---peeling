#!/usr/bin/env python3
"""Compare both plate and screen currents against RCA Class AB1 typical points."""
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parents[1]
out = root / "artifacts" / "6l6gc-g2-ab1-full-crosscheck-r0.2"
out.mkdir(parents=True, exist_ok=True)
p = subprocess.run(
    ["ngspice", "-b", "tests/AB763_6L6GC_G2_AB1_CROSSCHECK_R0.2.cir"],
    cwd=root, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT
)
(out / "ngspice.log").write_text(p.stdout)
if p.returncode:
    raise SystemExit(p.stdout)

def value(name):
    match = re.search(rf"(?im)^\s*{name}\s*=\s*([-+0-9.eE]+)", p.stdout)
    if not match:
        raise SystemExit(f"Missing {name} in ngspice output\n{p.stdout}")
    return float(match.group(1))

# RCA DATA 2/3 values are for two tubes; targets below are per tube.
points = [
    ("P1", 360, 270, -22.5, 88.0/2, 5.0/2),
    ("P2", 450, 350, -30.0, 95.0/2, 3.4/2),
    ("P3", 450, 400, -37.0, 116.0/2, 5.6/2),
]
lines = [
    "source=RCA 6L6-GC DATA 2/3 (8-60), Push-Pull Class AB1 Fixed Bias",
    "published_current_basis=two_tubes",
    "comparison_basis=per_tube",
    "acceptance_target_percent=10.0",
    "point,Va_V,Vg2_V,Vg1_V,Ia_catalog_per_tube_mA,Ia_model_mA,Ia_error_percent,Ig2_catalog_per_tube_mA,Ig2_model_mA,Ig2_error_percent",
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
(out / "summary.csv").write_text("\n".join(lines) + "\n")
(out / "disposition.txt").write_text(
    "Run completed; plate and screen currents were captured. A FAIL is a model-validity finding, not a solver failure.\n"
    "Do not retune either current branch to force agreement without a documented joint fitting procedure.\n"
    + "Out-of-tolerance points: " + (",".join(failed) if failed else "none") + "\n"
)
print("AB1 full current cross-check " + ("PASS" if not failed else "FAIL: " + ", ".join(failed)))
