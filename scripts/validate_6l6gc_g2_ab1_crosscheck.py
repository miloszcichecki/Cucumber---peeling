#!/usr/bin/env python3
"""Diagnostic cross-check of the 6L6GC G2 branch against RCA Class AB1 data.

RCA reports the cited push-pull currents for two tubes. The validator converts
those published pair currents to per-tube targets for comparison with the
single-tube subcircuit. This is diagnostic evidence, not a fitting gate.
"""
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parents[1]
out = root / "artifacts" / "6l6gc-g2-ab1-crosscheck"
out.mkdir(parents=True, exist_ok=True)
p = subprocess.run(
    ["ngspice", "-b", "tests/AB763_6L6GC_G2_AB1_CROSSCHECK_R0.1.cir"],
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

# Published RCA DATA 2/3 Class AB1 fixed-bias points; table currents are for 2 tubes.
points = [
    ("AB1_P1", 360, 270, -22.5, 5.0 / 2.0),
    ("AB1_P2", 450, 350, -30.0, 3.4 / 2.0),
    ("AB1_P3", 450, 400, -37.0, 5.6 / 2.0),
]
lines = [
    "source=RCA 6L6-GC DATA 2/3 (8-60), Push-Pull Class AB1 Fixed Bias",
    "published_current_basis=two_tubes",
    "comparison_basis=per_tube (published pair current divided by 2)",
    "diagnostic_status=COMPLETE",
    "acceptance_target_percent=10.0",
    "point,Va_V,Vg2_V,Vg1_V,Ig2_catalog_pair_mA,Ig2_catalog_per_tube_mA,Ig2_model_per_tube_mA,error_percent",
]
failed = []
for i, (name, va, vg2, vg1, target) in enumerate(points, 1):
    measured = value(f"ig2{i}_ma")
    pair_target = target * 2
    error = 100.0 * (measured / target - 1.0)
    lines.append(
        f"{name},{va},{vg2},{vg1},{pair_target:.3f},{target:.3f},{measured:.6f},{error:.3f}"
    )
    if abs(error) > 10:
        failed.append(name)

if "ngspice-45.2 done" not in p.stdout:
    raise SystemExit("ngspice-45.2 completion marker missing")
lines.append("multi_point_fit_status=" + ("PASS" if not failed else "FAIL"))
lines.append("out_of_tolerance_points=" + (",".join(failed) if failed else "none"))
(out / "summary.csv").write_text("\\n".join(lines) + "\\n")
(out / "disposition.txt").write_text(
    "Run completed and values were captured.\\n"
    "A FAIL is a model-validity finding, not a solver failure.\\n"
    "Do not retune the model to force agreement without a documented fit procedure.\\n"
    + "Out-of-tolerance points: " + (",".join(failed) if failed else "none") + "\\n"
)
print("DIAGNOSTIC COMPLETE; AB1 G2 cross-check " + ("PASS" if not failed else "FAIL: " + ", ".join(failed)))
