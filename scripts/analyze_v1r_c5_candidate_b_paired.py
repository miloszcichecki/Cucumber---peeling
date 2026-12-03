#!/usr/bin/env python3
"""Strict nominal gate for the candidate-B PNP mirror / single-NPN paired sweep."""
from pathlib import Path
import csv
import json
import re
import sys

ART = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("artifacts")
TARGET_I = 1.324780e-3
TARGET_Z = 58193.9178
rows = []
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
    "zka_1k_ohm": r"zka_1k\s*=\s*([-+0-9.eE]+)",
}
for path in sorted(ART.glob("B_PAIR_*.log")):
    match = re.search(r"RS(\d+)_RE(\d+)", path.name)
    if not match:
        raise SystemExit(f"Unrecognized paired-sweep log: {path.name}")
    rset, rout = map(int, match.groups())
    log = path.read_text(errors="replace")
    row = {"rset_ohm": rset, "pnp_output_emitter_ohm": rout, "temperature_c": 27}
    for key, pattern in PATTERNS.items():
        found = re.search(pattern, log, re.I | re.M)
        row[key] = float(found.group(1)) if found else None
    missing = [k for k, v in row.items() if k not in ("rset_ohm", "pnp_output_emitter_ohm", "temperature_c") and v is None]
    if missing:
        row["missing_fields"] = missing
        row["pass"] = False
    else:
        pnp_i, npn_i = abs(row["pnp_ic_a"]), abs(row["npn_ic_a"])
        row["current_error_pct"] = 100 * (npn_i / TARGET_I - 1)
        row["current_balance_error_pct"] = 100 * (abs(pnp_i - npn_i) / npn_i)
        row["zka_error_pct"] = 100 * (row["zka_1k_ohm"] / TARGET_Z - 1)
        row["pass"] = (
            abs(row["current_error_pct"]) <= 1
            and row["current_balance_error_pct"] <= 1
            and row["npn_vce_v"] >= 0.5
            and row["npn_vcb_v"] >= 0.2
            and row["pnp_vec_v"] >= 1.0
            and row["pnp_vbc_v"] >= 0.2
            and abs(row["zka_error_pct"]) <= 1
        )
    rows.append(row)

if len(rows) != 50:
    raise SystemExit(f"Expected 50 paired cases, found {len(rows)}")
fields = list(dict.fromkeys(k for row in rows for k in row))
with (ART / "C5_CANDIDATE_B_PAIRED.csv").open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
(ART / "C5_CANDIDATE_B_PAIRED.json").write_text(json.dumps(rows, indent=2) + "\n")

passed = [r for r in rows if r["pass"]]
print(f"Candidate-B paired nominal gate: {len(passed)}/{len(rows)} PASS")
if passed:
    for row in passed:
        print(f"PASS RSET={row['rset_ohm']} RE={row['pnp_output_emitter_ohm']} Z={row['zka_1k_ohm']:.2f}ohm Ierr={row['current_error_pct']:.3f}%")
else:
    ranked = sorted(
        rows,
        key=lambda r: (
            abs(r.get("zka_error_pct", 1e9))
            + max(0, abs(r.get("current_error_pct", 1e9))-1)*2
            + max(0, r.get("npn_vce_v", 0.0) is not None and 0.5-r["npn_vce_v"] or 0)*10
        )
    )
    print("Closest complete cases:")
    for row in ranked[:5]:
        print(row)
if len(passed) == 0:
    raise SystemExit("No candidate-B paired nominal point satisfies all unchanged electrical gates")
