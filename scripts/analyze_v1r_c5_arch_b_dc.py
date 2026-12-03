#!/usr/bin/env python3
"""Strict three-temperature DC compliance audit for C5 architecture-B reference."""
from pathlib import Path
import csv
import json
import re
import sys

ART = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("artifacts")
TARGET_A = 1.324780e-3
rows = []
PATTERNS = {
    "ka_v": r"v\(ka\)\s*=\s*([-+0-9.eE]+)",
    "pn1_v": r"v\(pn1\)\s*=\s*([-+0-9.eE]+)",
    "pload_b_v": r"v\(pload_b\)\s*=\s*([-+0-9.eE]+)",
    "pload_e_v": r"v\(pload_e\)\s*=\s*([-+0-9.eE]+)",
    "nload_base_v": r"v\(nload_base\)\s*=\s*([-+0-9.eE]+)",
    "nload_e_v": r"v\(nload_e\)\s*=\s*([-+0-9.eE]+)",
    "pnp_ic_a": r"@q_pload\[ic\]\s*=\s*([-+0-9.eE]+)",
    "pnp_ib_a": r"@q_pload\[ib\]\s*=\s*([-+0-9.eE]+)",
    "npn_ic_a": r"@q_nload\[ic\]\s*=\s*([-+0-9.eE]+)",
    "npn_ib_a": r"@q_nload\[ib\]\s*=\s*([-+0-9.eE]+)",
    "pnp_vec_v": r"pnp_vec\s*=\s*([-+0-9.eE]+)",
    "pnp_vbc_v": r"pnp_vbc\s*=\s*([-+0-9.eE]+)",
    "npn_vce_v": r"npn_vce\s*=\s*([-+0-9.eE]+)",
    "npn_vcb_v": r"npn_vcb\s*=\s*([-+0-9.eE]+)",
    "pnp_pce_w": r"pnp_pce\s*=\s*([-+0-9.eE]+)",
    "npn_pce_w": r"npn_pce\s*=\s*([-+0-9.eE]+)",
}
for path in sorted(ART.glob("ARCH_B_DC_T*.log")):
    match = re.search(r"T(0|27|50)", path.name)
    if not match:
        raise SystemExit(f"Unrecognized temperature in {path.name}")
    temp = int(match.group(1))
    log = path.read_text(errors="replace")
    row = {"temperature_c": temp}
    for key, pattern in PATTERNS.items():
        found = re.search(pattern, log, re.I | re.M)
        row[key] = float(found.group(1)) if found else None
    missing = [k for k, v in row.items() if k != "temperature_c" and v is None]
    if missing:
        row["missing_fields"] = missing
        row["pass"] = False
    else:
        pnp_i, npn_i = abs(row["pnp_ic_a"]), abs(row["npn_ic_a"])
        row["current_error_pct"] = 100 * (npn_i / TARGET_A - 1)
        row["current_balance_error_pct"] = 100 * (abs(pnp_i - npn_i) / npn_i)
        row["pass"] = (
            abs(row["current_error_pct"]) <= 1.0
            and row["current_balance_error_pct"] <= 1.0
            and row["npn_vce_v"] >= 0.5
            and row["pnp_vec_v"] >= 1.0
            and row["npn_vcb_v"] >= 0.2
            and row["pnp_vbc_v"] >= 0.2
        )
    rows.append(row)

if len(rows) != 3 or {r["temperature_c"] for r in rows} != {0, 27, 50}:
    raise SystemExit(f"Expected exactly 3 complete temperature decks, found {len(rows)}")

fields = list(dict.fromkeys(k for row in rows for k in row))
with (ART / "ARCH_B_DC_AUDIT.csv").open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
(ART / "ARCH_B_DC_AUDIT.json").write_text(json.dumps(rows, indent=2) + "\n")

for row in rows:
    print(
        f"T={row['temperature_c']}C PASS={row['pass']} "
        f"Ierr={row.get('current_error_pct')}% "
        f"balance={row.get('current_balance_error_pct')}% "
        f"VCE={row.get('npn_vce_v')}V VCB={row.get('npn_vcb_v')}V "
        f"VEC={row.get('pnp_vec_v')}V VBC={row.get('pnp_vbc_v')}V "
        f"PCE_N={row.get('npn_pce_w')}W PCE_P={row.get('pnp_pce_w')}W"
    )
passed = sum(bool(r["pass"]) for r in rows)
print(f"ARCH_B_DC_PASS={passed}/3")
if passed != 3:
    raise SystemExit("Candidate-B DC compliance gate failed; do not proceed to AC or production scoring")
