#!/usr/bin/env python3
"""Analyze the C4 V1C fine sweep; fail unless a physical load-cell point passes."""
from pathlib import Path
import csv, json, re, sys

ART = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("artifacts")
def pick(txt, pattern):
    m = re.search(pattern, txt, re.I | re.M)
    return float(m.group(1)) if m else None

rows = []
for path in sorted(ART.glob("C4F_*.log")):
    txt = path.read_text(errors="replace")
    rbm = re.search(r"RB(\d+)", path.name)
    rem = re.search(r"RE(\d+)", path.name)
    if not rbm or not rem:
        raise SystemExit(f"Unrecognized case filename: {path.name}")
    row = {
        "r_base_top_kohm": int(rbm.group(1)),
        "r_emitter_ohm": int(rem.group(1)),
        "ka_v": pick(txt, r"v\(ka\)\s*=\s*([-+0-9.eE]+)"),
        "pn1_v": pick(txt, r"v\(pn1\)\s*=\s*([-+0-9.eE]+)"),
        "nload_base_v": pick(txt, r"v\(nload_base\)\s*=\s*([-+0-9.eE]+)"),
        "nload_e_v": pick(txt, r"v\(nload_e\)\s*=\s*([-+0-9.eE]+)"),
        "nload_ic_a": pick(txt, r"@q_nload\[ic\]\s*=\s*([-+0-9.eE]+)"),
        "pload_ic_a": pick(txt, r"@q_pload\[ic\]\s*=\s*([-+0-9.eE]+)"),
        "vce_v": pick(txt, r"nload_vce\s*=\s*([-+0-9.eE]+)"),
        "zka_100_ohm": pick(txt, r"zka_100\s*=\s*([-+0-9.eE]+)"),
        "zka_1k_ohm": pick(txt, r"zka_1k\s*=\s*([-+0-9.eE]+)"),
        "zka_1k_phase_rad": pick(txt, r"zka_1k_phase\s*=\s*([-+0-9.eE]+)"),
        "zka_10k_ohm": pick(txt, r"zka_10k\s*=\s*([-+0-9.eE]+)"),
        "zka_10k_phase_rad": pick(txt, r"zka_10k_phase\s*=\s*([-+0-9.eE]+)"),
    }
    complete = all(row[k] is not None for k in ("nload_ic_a", "vce_v", "zka_1k_ohm"))
    if complete:
        row["current_error_pct"] = 100 * (row["nload_ic_a"] / 1.32478e-3 - 1)
        row["zka_error_pct"] = 100 * (row["zka_1k_ohm"] / 58193.9178 - 1)
        row["screen_pass"] = (
            abs(row["current_error_pct"]) <= 1.0
            and row["vce_v"] >= 0.5
            and abs(row["zka_error_pct"]) <= 1.0
        )
    else:
        row["screen_pass"] = False
    rows.append(row)

if len(rows) != 99:
    raise SystemExit(f"Expected 99 C4 fine-grid logs, found {len(rows)}")
fields = list(rows[0])
with (ART / "C4_V1C_FINE_SWEEP.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    w.writerows(rows)
(ART / "C4_V1C_FINE_SWEEP.json").write_text(json.dumps(rows, indent=2) + "\n")
passed = [r for r in rows if r["screen_pass"]]
ranked = sorted(rows, key=lambda r: (
    not r["screen_pass"],
    abs(r["current_error_pct"]) if r["current_error_pct"] is not None else 1e9,
    abs(r["zka_error_pct"]) if r["zka_error_pct"] is not None else 1e9
))
for r in ranked[:10]:
    print("RB={r_base_top_kohm}k RE={r_emitter_ohm}R I={nload_ic_a}A VCE={vce_v}V Z1k={zka_1k_ohm}ohm Ierr={current_error_pct}% Zerr={zka_error_pct}% PASS={screen_pass}".format(**r))
print(f"C4_V1C_SCREEN_PASS={len(passed)}/{len(rows)}")
if not passed:
    raise SystemExit("No C4 V1C operating point meets current, VCE and 1 kHz impedance gates")
