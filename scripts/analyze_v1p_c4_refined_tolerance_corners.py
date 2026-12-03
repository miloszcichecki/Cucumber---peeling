#!/usr/bin/env python3
"""Strictly analyze V1P +/-1% resistor corners for refined 38.6k/2.80k candidate."""
from pathlib import Path
import csv, json, re, sys

ART = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("artifacts")
rows = []
for p in sorted(ART.glob("C4P_*.log")):
    t = p.read_text(errors="replace")
    m = re.search(r"C4P_T(\d+)_N([01])([01])_P([01])([01])_L([01])_S([01])", p.name)
    if not m:
        raise SystemExit(f"Unrecognized C4 V1P log filename: {p.name}")
    temp, nrb, nre, prb, pre, pull, shunt = map(int, m.groups())
    def val(pattern):
        x = re.search(pattern, t, re.I | re.M)
        return float(x.group(1)) if x else None
    row = {
        "temperature_c": temp,
        "nload_base_top_ohm": 360000 * (1.01 if nrb else 0.99),
        "nload_emitter_ohm": 515 * (1.01 if nre else 0.99),
        "pload_base_top_ohm": 38600 * (1.01 if prb else 0.99),
        "pload_emitter_ohm": 2800 * (1.01 if pre else 0.99),
        "pn1_pullup_ohm": 1.30e6 * (1.01 if pull else 0.99),
        "ac_shunt_ohm": 65100 * (1.01 if shunt else 0.99),
        "ka_v": val(r"v\(ka\)\s*=\s*([-+0-9.eE]+)"),
        "pn1_v": val(r"v\(pn1\)\s*=\s*([-+0-9.eE]+)"),
        "pload_e_v": val(r"v\(pload_e\)\s*=\s*([-+0-9.eE]+)"),
        "nload_e_v": val(r"v\(nload_e\)\s*=\s*([-+0-9.eE]+)"),
        "nload_ic_a": val(r"@q_nload\[ic\]\s*=\s*([-+0-9.eE]+)"),
        "pload_ic_a": val(r"@q_pload\[ic\]\s*=\s*([-+0-9.eE]+)"),
        "vce_v": val(r"nload_vce\s*=\s*([-+0-9.eE]+)"),
        "pload_vec_v": val(r"pload_vec\s*=\s*([-+0-9.eE]+)"),
        "zka_1k_ohm": val(r"zka_1k\s*=\s*([-+0-9.eE]+)"),
        "zka_1k_phase_rad": val(r"zka_1k_phase\s*=\s*([-+0-9.eE]+)"),
    }
    complete = all(row[k] is not None for k in ("nload_ic_a", "pload_ic_a", "vce_v", "pload_vec_v", "zka_1k_ohm"))
    if complete:
        row["current_error_pct"] = 100 * (row["nload_ic_a"] / 1.32478e-3 - 1)
        row["current_balance_error_pct"] = 100 * (abs(row["pload_ic_a"]) / row["nload_ic_a"] - 1)
        row["zka_error_pct"] = 100 * (row["zka_1k_ohm"] / 58193.9178 - 1)
        row["screen_pass"] = (abs(row["current_error_pct"]) <= 1
                              and abs(row["current_balance_error_pct"]) <= 1
                              and row["vce_v"] >= 0.5
                              and row["pload_vec_v"] >= 1.0
                              and abs(row["zka_error_pct"]) <= 1)
    else:
        row["screen_pass"] = False
    rows.append(row)

if len(rows) != 192:
    raise SystemExit(f"Expected 192 C4 V1P logs, found {len(rows)}")
fields = list(rows[0])
with (ART / "C4_V1P_REFINED_TOLERANCE_CORNERS.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)
(ART / "C4_V1P_REFINED_TOLERANCE_CORNERS.json").write_text(json.dumps(rows, indent=2) + "\n")
passed = [r for r in rows if r["screen_pass"]]
for temp in (0, 27, 50):
    subset = [r for r in rows if r["temperature_c"] == temp]
    print(f"T={temp}C PASS={sum(r['screen_pass'] for r in subset)}/64 "
          f"Ierr=[{min(r['current_error_pct'] for r in subset):.3f},{max(r['current_error_pct'] for r in subset):.3f}]% "
          f"NPN_VCE=[{min(r['vce_v'] for r in subset):.3f},{max(r['vce_v'] for r in subset):.3f}]V "
          f"PNP_VEC=[{min(r['pload_vec_v'] for r in subset):.3f},{max(r['pload_vec_v'] for r in subset):.3f}]V "
          f"Zerr=[{min(r['zka_error_pct'] for r in subset):.3f},{max(r['zka_error_pct'] for r in subset):.3f}]%")
print(f"C4_V1P_CORNER_PASS={len(passed)}/{len(rows)}")
if len(passed) != len(rows):
    raise SystemExit("One or more independent +/-1% V1P resistor/temperature corners failed")
