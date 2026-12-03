#!/usr/bin/env python3
"""Analyze all C4 V1I resistor and temperature corners; require every corner to pass."""
from pathlib import Path
from itertools import product
import csv, json, re, sys

ART = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("artifacts")
rows = []
for p in sorted(ART.glob("C4I_*.log")):
    t = p.read_text(errors="replace")
    m = re.search(r"C4I_T(\d+)_B([01])_E([01])_P([01])_S([01])", p.name)
    if not m:
        raise SystemExit(f"Unrecognized corner filename: {p.name}")
    temp, b, e, pull, shunt = map(int, m.groups())
    rb = 309.0 * (1.01 if b else 0.99)
    re_ = 515.0 * (1.01 if e else 0.99)
    rp = 1.30 * (1.01 if pull else 0.99)
    rr = 65.1 * (1.01 if shunt else 0.99)
    def val(pattern):
        x = re.search(pattern, t, re.I | re.M)
        return float(x.group(1)) if x else None
    row = {
        "temperature_c": temp, "r_nload_base_top_kohm": rb,
        "r_nload_emitter_ohm": re_, "r_pn1_pullup_mohm": rp,
        "r_rp_shunt_kohm": rr,
        "ka_v": val(r"v\(ka\)\s*=\s*([-+0-9.eE]+)"),
        "pn1_v": val(r"v\(pn1\)\s*=\s*([-+0-9.eE]+)"),
        "nload_ic_a": val(r"@q_nload\[ic\]\s*=\s*([-+0-9.eE]+)"),
        "pload_ic_a": val(r"@q_pload\[ic\]\s*=\s*([-+0-9.eE]+)"),
        "vce_v": val(r"nload_vce\s*=\s*([-+0-9.eE]+)"),
        "zka_100_ohm": val(r"zka_100\s*=\s*([-+0-9.eE]+)"),
        "zka_1k_ohm": val(r"zka_1k\s*=\s*([-+0-9.eE]+)"),
        "zka_1k_phase_rad": val(r"zka_1k_phase\s*=\s*([-+0-9.eE]+)"),
        "zka_10k_ohm": val(r"zka_10k\s*=\s*([-+0-9.eE]+)"),
        "zka_10k_phase_rad": val(r"zka_10k_phase\s*=\s*([-+0-9.eE]+)"),
    }
    complete = all(row[k] is not None for k in ("nload_ic_a", "vce_v", "zka_1k_ohm"))
    if complete:
        row["current_error_pct"] = 100 * (row["nload_ic_a"] / 1.32478e-3 - 1)
        row["zka_error_pct"] = 100 * (row["zka_1k_ohm"] / 58193.9178 - 1)
        row["screen_pass"] = abs(row["current_error_pct"]) <= 1 and row["vce_v"] >= 0.5 and abs(row["zka_error_pct"]) <= 1
    else:
        row["screen_pass"] = False
    rows.append(row)

if len(rows) != 48:
    raise SystemExit(f"Expected 48 C4 V1I corner logs, found {len(rows)}")
fields = list(rows[0])
with (ART / "C4_V1I_CORNER_SWEEP.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)
(ART / "C4_V1I_CORNER_SWEEP.json").write_text(json.dumps(rows, indent=2) + "\n")
passed = [r for r in rows if r["screen_pass"]]
for temp in (0, 27, 50):
    subset = [r for r in rows if r["temperature_c"] == temp]
    print(f"T={temp}C PASS={sum(r['screen_pass'] for r in subset)}/{len(subset)} "
          f"Ierr=[{min(r['current_error_pct'] for r in subset):.3f},{max(r['current_error_pct'] for r in subset):.3f}]% "
          f"VCE=[{min(r['vce_v'] for r in subset):.3f},{max(r['vce_v'] for r in subset):.3f}]V "
          f"Zerr=[{min(r['zka_error_pct'] for r in subset):.3f},{max(r['zka_error_pct'] for r in subset):.3f}]%")
print(f"C4_V1I_CORNER_PASS={len(passed)}/{len(rows)}")
if len(passed) != len(rows):
    raise SystemExit("One or more C4 V1I resistor/temperature corners failed the local acceptance screen")
