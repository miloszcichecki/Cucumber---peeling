#!/usr/bin/env python3
"""Analyze the C4 V1J temperature-compensated base-divider sweep."""
from pathlib import Path
import csv, json, re, sys

ART = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("artifacts")
rows = []
for p in sorted(ART.glob("C4J_*.log")):
    t = p.read_text(errors="replace")
    m = re.search(r"C4J_T(\d+)C_RB(\d+)", p.name)
    temp, rb = map(int, m.groups())
    def val(pattern):
        x = re.search(pattern, t, re.I | re.M)
        return float(x.group(1)) if x else None
    row = {
        "temperature_c": temp, "r_nload_base_top_kohm": rb,
        "r_nload_emitter_ohm": 515, "r_pn1_pullup_mohm": 1.30,
        "r_rp_shunt_kohm": 65.1,
        "ka_v": val(r"v\(ka\)\s*=\s*([-+0-9.eE]+)"),
        "pn1_v": val(r"v\(pn1\)\s*=\s*([-+0-9.eE]+)"),
        "nload_bias_v": val(r"v\(nload_b\)\s*=\s*([-+0-9.eE]+)"),
        "nload_base_v": val(r"v\(nload_base\)\s*=\s*([-+0-9.eE]+)"),
        "nload_e_v": val(r"v\(nload_e\)\s*=\s*([-+0-9.eE]+)"),
        "nload_comp_v": val(r"v\(nload_bcomp\)\s*=\s*([-+0-9.eE]+)"),
        "nload_ic_a": val(r"@q_nload\[ic\]\s*=\s*([-+0-9.eE]+)"),
        "pload_ic_a": val(r"@q_pload\[ic\]\s*=\s*([-+0-9.eE]+)"),
        "nload_comp_ic_a": val(r"@q_nload_comp\[ic\]\s*=\s*([-+0-9.eE]+)"),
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

if len(rows) != 21:
    raise SystemExit(f"Expected 21 C4 V1J logs, found {len(rows)}")
fields = list(rows[0])
with (ART / "C4_V1J_TEMP_COMP_SWEEP.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)
(ART / "C4_V1J_TEMP_COMP_SWEEP.json").write_text(json.dumps(rows, indent=2) + "\n")
passed_rbs = []
for rb in sorted({r["r_nload_base_top_kohm"] for r in rows}):
    subset = [r for r in rows if r["r_nload_base_top_kohm"] == rb]
    ok = len(subset) == 3 and all(r["screen_pass"] for r in subset)
    if ok:
        passed_rbs.append(rb)
    print(f"RB={rb}k PASS={sum(r['screen_pass'] for r in subset)}/3 "
          f"Ierr=[{min(r['current_error_pct'] for r in subset):.3f},{max(r['current_error_pct'] for r in subset):.3f}]% "
          f"VCE=[{min(r['vce_v'] for r in subset):.3f},{max(r['vce_v'] for r in subset):.3f}]V "
          f"Zerr=[{min(r['zka_error_pct'] for r in subset):.3f},{max(r['zka_error_pct'] for r in subset):.3f}]%")
print(f"C4_V1J_ALL_TEMP_PASS={passed_rbs}")
if not passed_rbs:
    raise SystemExit("No compensated base-divider value passes all three temperatures")
