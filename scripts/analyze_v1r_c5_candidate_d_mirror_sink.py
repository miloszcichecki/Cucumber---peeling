#!/usr/bin/env python3
"""Strict nominal screen for candidate D complementary current mirrors."""
from pathlib import Path
import csv
import json
import re
import sys

ART = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("artifacts")
TARGET_I = 1.324780e-3
TARGET_Z = 58193.9178
PATTERNS = {
    "pn1_v": r"v\(pn1\)\s*=\s*([-+0-9.eE]+)",
    "pnp_ic_a": r"@q_pload\[ic\]\s*=\s*([-+0-9.eE]+)",
    "pnp_ref_ic_a": r"@q_pload_ref\[ic\]\s*=\s*([-+0-9.eE]+)",
    "npn_ic_a": r"@q_nload\[ic\]\s*=\s*([-+0-9.eE]+)",
    "npn_ref_ic_a": r"@q_nload_ref\[ic\]\s*=\s*([-+0-9.eE]+)",
    "pnp_vec_v": r"pnp_vec\s*=\s*([-+0-9.eE]+)",
    "pnp_vbc_v": r"pnp_vbc\s*=\s*([-+0-9.eE]+)",
    "npn_vce_v": r"npn_vce\s*=\s*([-+0-9.eE]+)",
    "npn_vcb_v": r"npn_vcb\s*=\s*([-+0-9.eE]+)",
    "pnp_pce_w": r"pnp_pce\s*=\s*([-+0-9.eE]+)",
    "npn_pce_w": r"npn_pce\s*=\s*([-+0-9.eE]+)",
    "zka_100_ohm": r"zka_100\s*=\s*([-+0-9.eE]+)",
    "zka_1k_ohm": r"zka_1k\s*=\s*([-+0-9.eE]+)",
    "zka_10k_ohm": r"zka_10k\s*=\s*([-+0-9.eE]+)",
    "zka_phase_1k_deg": r"zka_phase_1k\s*=\s*([-+0-9.eE]+)",
}
rows = []
for path in sorted(ART.glob("C5_D_NPN_SET_*.log")):
    match = re.search(r"SET_(\d+)", path.name)
    if not match:
        raise SystemExit(f"Unrecognized candidate-D log: {path.name}")
    rset = int(match.group(1))
    log = path.read_text(errors="replace")
    row = {"nload_mirror_set_ohm": rset, "temperature_c": 27}
    if re.search(r"singular matrix|gmin stepping failed|source stepping failed", log, re.I):
        row["solver_warning"] = "singular/failed operating-point convergence"
        row["pass"] = False
        rows.append(row)
        continue
    for key, pattern in PATTERNS.items():
        found = re.search(pattern, log, re.I | re.M)
        row[key] = float(found.group(1)) if found else None
    missing = [k for k, v in row.items() if v is None]
    if missing:
        row["missing_fields"] = missing
        row["pass"] = False
    else:
        pnp_i, npn_i = abs(row["pnp_ic_a"]), abs(row["npn_ic_a"])
        row["current_error_pct"] = 100 * (npn_i / TARGET_I - 1)
        row["current_balance_error_pct"] = 100 * abs(pnp_i - npn_i) / npn_i
        row["pnp_mirror_error_pct"] = 100 * abs(pnp_i - abs(row["pnp_ref_ic_a"])) / abs(row["pnp_ref_ic_a"])
        row["npn_mirror_error_pct"] = 100 * abs(npn_i - abs(row["npn_ref_ic_a"])) / abs(row["npn_ref_ic_a"])
        row["zka_error_pct"] = 100 * (row["zka_1k_ohm"] / TARGET_Z - 1)
        row["pass"] = (
            abs(row["current_error_pct"]) <= 1
            and row["current_balance_error_pct"] <= 1
            and row["pnp_mirror_error_pct"] <= 1
            and row["npn_mirror_error_pct"] <= 1
            and row["npn_vce_v"] >= 0.5
            and row["npn_vcb_v"] >= 0.2
            and row["pnp_vec_v"] >= 1.0
            and row["pnp_vbc_v"] >= 0.2
            and abs(row["zka_error_pct"]) <= 1
        )
    rows.append(row)

if len(rows) != 9:
    raise SystemExit(f"Expected 9 candidate-D cases, found {len(rows)}")
fields = list(dict.fromkeys(k for row in rows for k in row))
with (ART / "C5_CANDIDATE_D_MIRROR_SINK.csv").open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
(ART / "C5_CANDIDATE_D_MIRROR_SINK.json").write_text(json.dumps(rows, indent=2) + "\n")

passed = [r for r in rows if r["pass"]]
for row in rows:
    print(f"R_NLOAD_SET={row['nload_mirror_set_ohm']} PASS={row['pass']} Ierr={row.get('current_error_pct')}% balance={row.get('current_balance_error_pct')}% NPNmirror={row.get('npn_mirror_error_pct')}% VCE={row.get('npn_vce_v')}V VCB={row.get('npn_vcb_v')}V PNPVEC={row.get('pnp_vec_v')}V Z1k={row.get('zka_1k_ohm')}ohm Zerr={row.get('zka_error_pct')}%")
print(f"CANDIDATE_D_NOMINAL_PASS={len(passed)}/{len(rows)}")
if not passed:
    raise SystemExit("Candidate D has no point passing all nominal electrical gates")
