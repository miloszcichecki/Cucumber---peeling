#!/usr/bin/env python3
"""Strict three-temperature gate for candidate D complementary mirrors."""
from pathlib import Path
import csv
import json
import re
import sys

ART = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("artifacts")
TARGET_I = 1.324780e-3
TARGET_Z = 58193.9178
PATTERNS = {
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
for path in sorted(ART.glob("C5_D_SELECTED_T*.log")):
    match = re.search(r"T(0|27|50)", path.name)
    if not match:
        raise SystemExit(f"Unrecognized temperature: {path.name}")
    temp = int(match.group(1))
    log = path.read_text(errors="replace")
    row = {"temperature_c": temp, "nload_mirror_set_ohm": 8500, "pn1_pullup_ohm": 750000}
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

if len(rows) != 3 or {r["temperature_c"] for r in rows} != {0, 27, 50}:
    raise SystemExit(f"Expected 3 candidate-D temperature cases, found {len(rows)}")
fields = list(dict.fromkeys(k for row in rows for k in row))
with (ART / "C5_CANDIDATE_D_SELECTED_TEMP.csv").open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
(ART / "C5_CANDIDATE_D_SELECTED_TEMP.json").write_text(json.dumps(rows, indent=2) + "\n")
for r in rows:
    print(f"T={r['temperature_c']}C PASS={r['pass']} Ierr={r.get('current_error_pct')}% balance={r.get('current_balance_error_pct')}% PNPmirror={r.get('pnp_mirror_error_pct')}% NPNmirror={r.get('npn_mirror_error_pct')}% VCE={r.get('npn_vce_v')}V VCB={r.get('npn_vcb_v')}V VEC={r.get('pnp_vec_v')}V VBC={r.get('pnp_vbc_v')}V Z1k={r.get('zka_1k_ohm')}ohm Zerr={r.get('zka_error_pct')}%")
if sum(bool(r.get("pass")) for r in rows) != 3:
    raise SystemExit("Candidate D selected point failed at least one temperature")
