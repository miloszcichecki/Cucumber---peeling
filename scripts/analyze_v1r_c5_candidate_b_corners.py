#!/usr/bin/env python3
"""Strict every-corner gate for candidate-B PNP mirror / single-NPN sink."""
from pathlib import Path
import csv
import json
import re
import sys

ART = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("artifacts")
TARGET_I = 1.324780e-3
TARGET_Z = 58193.9178
NOMINAL = {
    "nrb": 341000.0, "nrbottom": 100000.0, "nre": 620.0,
    "pout": 2490.0, "pref": 2500.0, "pset": 8200.0,
    "pull": 1_000_000.0, "shunt": 65_100.0,
}
PATTERNS = {
    "ka_v": r"v\(ka\)\s*=\s*([-+0-9.eE]+)",
    "pn1_v": r"v\(pn1\)\s*=\s*([-+0-9.eE]+)",
    "pnp_ic_a": r"@q_pload\[ic\]\s*=\s*([-+0-9.eE]+)",
    "pnp_ib_a": r"@q_pload\[ib\]\s*=\s*([-+0-9.eE]+)",
    "pnp_ref_ic_a": r"@q_pload_ref\[ic\]\s*=\s*([-+0-9.eE]+)",
    "npn_ic_a": r"@q_nload\[ic\]\s*=\s*([-+0-9.eE]+)",
    "npn_ib_a": r"@q_nload\[ib\]\s*=\s*([-+0-9.eE]+)",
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
for path in sorted(ART.glob("B_CORNER_T*_B*.log")):
    match = re.search(r"T(0|27|50)_B([01]{8})", path.name)
    if not match:
        raise SystemExit(f"Unrecognized corner log: {path.name}")
    temp, bitstr = int(match.group(1)), match.group(2)
    row = {"temperature_c": temp, "corner_bits": bitstr}
    for key, nominal in NOMINAL.items():
        bit = int(bitstr[list(NOMINAL).index(key)])
        row[key + "_ohm"] = nominal * (1.01 if bit else 0.99)
    log = path.read_text(errors="replace")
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

if len(rows) != 768:
    raise SystemExit(f"Expected 768 corner logs, found {len(rows)}")
fields = list(dict.fromkeys(k for row in rows for k in row))
with (ART / "C5_CANDIDATE_B_CORNERS.csv").open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
(ART / "C5_CANDIDATE_B_CORNERS.json").write_text(json.dumps(rows, indent=2) + "\n")

passed = [r for r in rows if r["pass"]]
for temp in (0, 27, 50):
    subset = [r for r in rows if r["temperature_c"] == temp]
    valid = [r for r in subset if r.get("current_error_pct") is not None]
    print(
        f"T={temp}C PASS={sum(r['pass'] for r in subset)}/256 "
        f"Ierr=[{min(r['current_error_pct'] for r in valid):.3f},{max(r['current_error_pct'] for r in valid):.3f}]% "
        f"balance=[{min(r['current_balance_error_pct'] for r in valid):.3f},{max(r['current_balance_error_pct'] for r in valid):.3f}]% "
        f"VCE=[{min(r['npn_vce_v'] for r in valid):.3f},{max(r['npn_vce_v'] for r in valid):.3f}]V "
        f"VEC=[{min(r['pnp_vec_v'] for r in valid):.3f},{max(r['pnp_vec_v'] for r in valid):.3f}]V "
        f"Zerr=[{min(r['zka_error_pct'] for r in valid):.3f},{max(r['zka_error_pct'] for r in valid):.3f}]%"
    )
print(f"CANDIDATE_B_CORNER_PASS={len(passed)}/{len(rows)}")
if len(passed) != len(rows):
    raise SystemExit("At least one independent +/-1% resistor/temperature corner failed; candidate is not robust")
