#!/usr/bin/env python3
"""Group candidate-B base-feed sweep by resistor and enforce all-temperature gates."""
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
for path in sorted(ART.glob("B_NPN_RB*_T*.log")):
    match = re.search(r"RB(\d+)_T(0|27|50)", path.name)
    if not match:
        raise SystemExit(f"Unrecognized log filename: {path.name}")
    rb, temp = map(int, match.groups())
    log = path.read_text(errors="replace")
    row = {"nload_base_top_ohm": rb, "temperature_c": temp}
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
        row["mirror_error_pct"] = 100 * abs(pnp_i - abs(row["pnp_ref_ic_a"])) / abs(row["pnp_ref_ic_a"])
        row["zka_error_pct"] = 100 * (row["zka_1k_ohm"] / TARGET_Z - 1)
        row["pass"] = (
            abs(row["current_error_pct"]) <= 1
            and row["current_balance_error_pct"] <= 1
            and row["mirror_error_pct"] <= 1
            and row["npn_vce_v"] >= 0.5
            and row["npn_vcb_v"] >= 0.2
            and row["pnp_vec_v"] >= 1.0
            and row["pnp_vbc_v"] >= 0.2
            and abs(row["zka_error_pct"]) <= 1
        )
    rows.append(row)

if len(rows) != 15:
    raise SystemExit(f"Expected 15 cases, found {len(rows)}")
fields = list(dict.fromkeys(k for row in rows for k in row))
with (ART / "C5_CANDIDATE_B_NPN_RB_TEMP.csv").open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
(ART / "C5_CANDIDATE_B_NPN_RB_TEMP.json").write_text(json.dumps(rows, indent=2) + "\n")

groups = {}
for row in rows:
    groups.setdefault(row["nload_base_top_ohm"], []).append(row)
passing = []
for rb, group in sorted(groups.items()):
    group_pass = len(group) == 3 and all(r["pass"] for r in group) and {r["temperature_c"] for r in group} == {0, 27, 50}
    if group_pass:
        passing.append(rb)
    print(f"R_NLOAD_BTOP={rb} all_temp_pass={group_pass} "
          f"Ierr=[{min(r.get('current_error_pct', 999) for r in group):.3f},{max(r.get('current_error_pct', 999) for r in group):.3f}]% "
          f"Zerr=[{min(r.get('zka_error_pct', 999) for r in group):.3f},{max(r.get('zka_error_pct', 999) for r in group):.3f}]%")
print(f"CANDIDATE_B_ALL_TEMP_RESISTOR_PASSES={passing}")
if not passing:
    raise SystemExit("No NPN base-feed resistor passed all three temperatures and strict electrical gates")
