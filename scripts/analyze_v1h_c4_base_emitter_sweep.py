#!/usr/bin/env python3
"""Strictly analyze the C4 V1H base/emitter refinement sweep."""
from pathlib import Path
import csv, json, re, sys

ART = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("artifacts")
rows = []
for p in sorted(ART.glob("C4H_*.log")):
    t = p.read_text(errors="replace")
    m = re.search(r"RB(\d+)_RE(\d+)", p.name)
    def val(pattern):
        x = re.search(pattern, t, re.I | re.M)
        return float(x.group(1)) if x else None
    row = {
        "r_nload_base_top_kohm": int(m.group(1)),
        "r_nload_emitter_ohm": int(m.group(2)),
        "r_pn1_pullup_mohm": 1.30,
        "r_rp_shunt_kohm": 65.1,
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
if len(rows) != 9:
    raise SystemExit(f"Expected 9 C4 V1H logs, found {len(rows)}")
fields = list(rows[0])
with (ART / "C4_V1H_BASE_EMITTER_SWEEP.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)
(ART / "C4_V1H_BASE_EMITTER_SWEEP.json").write_text(json.dumps(rows, indent=2) + "\n")
for r in rows:
    print("RB={r_nload_base_top_kohm}k RE={r_nload_emitter_ohm}R I={nload_ic_a}A VCE={vce_v}V Z1k={zka_1k_ohm}ohm Ierr={current_error_pct}% Zerr={zka_error_pct}% PASS={screen_pass}".format(**r))
passed = [r for r in rows if r["screen_pass"]]
print(f"C4_V1H_SCREEN_PASS={len(passed)}/{len(rows)}")
if not passed:
    raise SystemExit("No C4 V1H base/emitter point meets current, VCE and 1 kHz impedance gates")
