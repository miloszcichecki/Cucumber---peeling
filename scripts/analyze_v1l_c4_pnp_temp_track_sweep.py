#!/usr/bin/env python3
"""Strictly analyze V1L PNP upper-feed temperature-tracking sweep."""
from pathlib import Path
import csv, json, re, sys

ART = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("artifacts")
rows = []
for p in sorted(ART.glob("C4L_*.log")):
    t = p.read_text(errors="replace")
    m = re.search(r"C4L_T(\d+)_D([12])_PB(\d+)_PE(\d+)", p.name)
    if not m:
        raise SystemExit(f"Unrecognized C4 V1L log filename: {p.name}")
    temp, diode_count, pnp_top, pnp_emitter = map(int, m.groups())
    def val(pattern):
        x = re.search(pattern, t, re.I | re.M)
        return float(x.group(1)) if x else None
    row = {
        "temperature_c": temp, "pnp_tracking_diode_count": diode_count,
        "pnp_base_top_ohm": pnp_top * 1000, "pnp_emitter_ohm": pnp_emitter,
        "npn_base_top_ohm": 360000,
        "ka_v": val(r"v\(ka\)\s*=\s*([-+0-9.eE]+)"),
        "pn1_v": val(r"v\(pn1\)\s*=\s*([-+0-9.eE]+)"),
        "pload_b_v": val(r"v\(pload_b\)\s*=\s*([-+0-9.eE]+)"),
        "pload_feed_v": val(r"v\(pload_feed\)\s*=\s*([-+0-9.eE]+)"),
        "pload_e_v": val(r"v\(pload_e\)\s*=\s*([-+0-9.eE]+)"),
        "nload_base_v": val(r"v\(nload_base\)\s*=\s*([-+0-9.eE]+)"),
        "nload_e_v": val(r"v\(nload_e\)\s*=\s*([-+0-9.eE]+)"),
        "nload_comp_v": val(r"v\(nload_bcomp\)\s*=\s*([-+0-9.eE]+)"),
        "nload_ic_a": val(r"@q_nload\[ic\]\s*=\s*([-+0-9.eE]+)"),
        "pload_ic_a": val(r"@q_pload\[ic\]\s*=\s*([-+0-9.eE]+)"),
        "nload_comp_ic_a": val(r"@q_nload_comp\[ic\]\s*=\s*([-+0-9.eE]+)"),
        "vce_v": val(r"nload_vce\s*=\s*([-+0-9.eE]+)"),
        "pload_vec_v": val(r"pload_vec\s*=\s*([-+0-9.eE]+)"),
        "zka_100_ohm": val(r"zka_100\s*=\s*([-+0-9.eE]+)"),
        "zka_1k_ohm": val(r"zka_1k\s*=\s*([-+0-9.eE]+)"),
        "zka_1k_phase_rad": val(r"zka_1k_phase\s*=\s*([-+0-9.eE]+)"),
        "zka_10k_ohm": val(r"zka_10k\s*=\s*([-+0-9.eE]+)"),
        "zka_10k_phase_rad": val(r"zka_10k_phase\s*=\s*([-+0-9.eE]+)"),
    }
    complete = all(row[k] is not None for k in ("nload_ic_a", "pload_ic_a", "vce_v", "pload_vec_v", "zka_1k_ohm"))
    if complete:
        row["current_error_pct"] = 100 * (row["nload_ic_a"] / 1.32478e-3 - 1)
        row["current_balance_error_pct"] = 100 * (abs(row["pload_ic_a"]) / row["nload_ic_a"] - 1)
        row["zka_error_pct"] = 100 * (row["zka_1k_ohm"] / 58193.9178 - 1)
        row["nload_headroom_pass"] = row["vce_v"] >= 0.5
        row["pload_headroom_pass"] = row["pload_vec_v"] >= 1.0
        row["screen_pass"] = (abs(row["current_error_pct"]) <= 1
                              and abs(row["current_balance_error_pct"]) <= 1
                              and row["nload_headroom_pass"]
                              and row["pload_headroom_pass"]
                              and abs(row["zka_error_pct"]) <= 1)
    else:
        row["screen_pass"] = False
    rows.append(row)

if len(rows) != 150:
    raise SystemExit(f"Expected 150 C4 V1L logs, found {len(rows)}")
fields = list(rows[0])
with (ART / "C4_V1L_PNP_TEMP_TRACK_SWEEP.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)
(ART / "C4_V1L_PNP_TEMP_TRACK_SWEEP.json").write_text(json.dumps(rows, indent=2) + "\n")
passing = []
for diode_count, pnp_top, pnp_emitter in sorted({
    (r["pnp_tracking_diode_count"], r["pnp_base_top_ohm"], r["pnp_emitter_ohm"]) for r in rows
}):
    subset = [r for r in rows if r["pnp_tracking_diode_count"] == diode_count
              and r["pnp_base_top_ohm"] == pnp_top and r["pnp_emitter_ohm"] == pnp_emitter]
    if len(subset) != 3:
        raise SystemExit(f"Incomplete temperature triplet: D={diode_count}, RB={pnp_top}, RE={pnp_emitter}")
    ok = all(r["screen_pass"] for r in subset)
    if ok:
        passing.append((diode_count, pnp_top, pnp_emitter))
    print(f"D={diode_count} PNP_RB={pnp_top/1000:.0f}k RE={pnp_emitter}R PASS={sum(r['screen_pass'] for r in subset)}/3 "
          f"Ierr=[{min(r['current_error_pct'] for r in subset):.3f},{max(r['current_error_pct'] for r in subset):.3f}]% "
          f"balance_max={max(abs(r['current_balance_error_pct']) for r in subset):.3f}% "
          f"NPN_VCE=[{min(r['vce_v'] for r in subset):.3f},{max(r['vce_v'] for r in subset):.3f}]V "
          f"PNP_VEC=[{min(r['pload_vec_v'] for r in subset):.3f},{max(r['pload_vec_v'] for r in subset):.3f}]V "
          f"Zerr=[{min(r['zka_error_pct'] for r in subset):.3f},{max(r['zka_error_pct'] for r in subset):.3f}]%")
print(f"C4_V1L_ALL_TEMP_PASS={passing}")
if not passing:
    raise SystemExit("No PNP temperature-tracking candidate passes all-temperature electrical gates")
