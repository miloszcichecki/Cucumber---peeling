#!/usr/bin/env python3
"""Compare canonical 6L6GC G2 branch against RCA ET-T1515A page-6 chart grid."""
from pathlib import Path
import re, subprocess

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "artifacts" / "6l6gc-rca-page6-g2"
OUT.mkdir(parents=True, exist_ok=True)
VAS = [100, 200, 300, 400, 500, 600]
EC2S = [50, 100, 150, 200, 250, 300, 350, 400]
p = subprocess.run(
    ["ngspice", "-b", "tests/AB763_6L6GC_RCA_ETT1515A_PAGE6_G2_R0.1.cir"],
    cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT
)
(OUT / "ngspice.log").write_text(p.stdout)
if p.returncode:
    raise SystemExit(p.stdout)
rows = ["source,graph,Ec1_V,Ec2_V,Va_V,Vg1_V,Ig2_model_mA,delta_vs_same_Ec2_first_Va_percent"]
by_ec2 = {}
for ec2 in EC2S:
    vals = []
    for va in VAS:
        name = f"ig2_e{ec2}_v{va}_ma"
        m = re.search(rf"(?im)^\\s*{name}\\s*=\\s*([-+0-9.eE]+)", p.stdout)
        if not m:
            raise SystemExit(f"Missing {name} in ngspice output")
        vals.append(float(m.group(1)))
    by_ec2[ec2] = vals
    ref = vals[0]
    for va, current in zip(VAS, vals):
        delta = 100.0 * (current / ref - 1.0) if ref else 0.0
        rows.append(f"GE/RCA ET-T1515A,K-55611-TD58-7,0,{ec2},{va},0,{current:.9f},{delta:.9f}")
    spread = max(vals)-min(vals)
    if spread > 1e-8:
        raise SystemExit(f"Expected Va-independent canonical branch; Ec2={ec2}, spread={spread}")
if "ngspice-45.2 done" not in p.stdout:
    raise SystemExit("ngspice-45.2 completion marker missing")
(OUT / "canonical_model_grid.csv").write_text("\\n".join(rows) + "\\n")
summary = [
    "run_status=COMPLETE",
    "source_graph=RCA/GE ET-T1515A page 6, K-55611-TD58-7",
    "source_conditions=Ef rated; Ec1=0V; Ec2=50..400V",
    "model=unchanged models/6l6gc.inc",
    "Va_grid_V=100,200,300,400,500,600",
    "result=CANONICAL_G2_BRANCH_HAS_ZERO_VA_DEPENDENCE_BY_CONSTRUCTION",
    "physical_curve_digitization=NOT_INCLUDED",
]
(OUT / "disposition.txt").write_text("\\n".join(summary) + "\\n")
print("RCA page-6 G2 comparison fixture: PASS; 48 model operating points captured; physical graph digitization remains separate.")
