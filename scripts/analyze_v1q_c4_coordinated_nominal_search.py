#!/usr/bin/env python3
"""Strictly rank coordinated C4 V1Q nominal candidates across 0/27/50 C."""
from pathlib import Path
import csv, json, re, sys

ART = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("artifacts")
rows = []
for p in sorted(ART.glob("C4Q_*.log")):
    t = p.read_text(errors="replace")
    m = re.search(r"C4Q_T(\\d+)_NB(\\d+)_NE(\\d+)_PB(\\d+)_PE(\\d+)", p.name)
    if not m:
        raise SystemExit(f"Unrecognized C4 V1Q log filename: {p.name}")
    temp, nb, ne, pb10, pe = map(int, m.groups())
    def val(pattern):
        x = re.search(pattern, t, re.I | re.M)
        return float(x.group(1)) if x else None
    row = {
        "temperature_c": temp, "nload_base_top_ohm": nb*1000,
        "nload_emitter_ohm": ne, "pload_base_top_ohm": pb10*100,
        "pload_emitter_ohm": pe,
        "nload_ic_a": val(r"@q_nload\\[ic\\]\\s*=\\s*([-+0-9.eE]+)"),
        "pload_ic_a": val(r"@q_pload\\[ic\\]\\s*=\\s*([-+0-9.eE]+)"),
        "vce_v": val(r"nload_vce\\s*=\\s*([-+0-9.eE]+)"),
        "pload_vec_v": val(r"pload_vec\\s*=\\s*([-+0-9.eE]+)"),
        "zka_1k_ohm": val(r"zka_1k\\s*=\\s*([-+0-9.eE]+)"),
    }
    complete = all(row[k] is not None for k in ("nload_ic_a","pload_ic_a","vce_v","pload_vec_v","zka_1k_ohm"))
    if complete:
        row["current_error_pct"] = 100*(row["nload_ic_a"]/1.32478e-3-1)
        row["current_balance_error_pct"] = 100*(abs(row["pload_ic_a"])/row["nload_ic_a"]-1)
        row["zka_error_pct"] = 100*(row["zka_1k_ohm"]/58193.9178-1)
        margins = [
            1-abs(row["current_error_pct"]),
            1-abs(row["current_balance_error_pct"]),
            (row["vce_v"]-0.5),
            (row["pload_vec_v"]-1.0),
            1-abs(row["zka_error_pct"]),
        ]
        row["screen_pass"] = all(x >= 0 for x in margins)
        row["minimum_margin"] = min(margins)
    else:
        row["screen_pass"] = False
        row["minimum_margin"] = -999
    rows.append(row)

expected = 4*4*5*5*3
if len(rows) != expected:
    raise SystemExit(f"Expected {expected} C4 V1Q logs, found {len(rows)}")
fields = list(rows[0])
with (ART/"C4_V1Q_COORDINATED_NOMINAL.csv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)
(ART/"C4_V1Q_COORDINATED_NOMINAL.json").write_text(json.dumps(rows,indent=2)+"\\n")

candidates=[]
for key in sorted({(r["nload_base_top_ohm"],r["nload_emitter_ohm"],r["pload_base_top_ohm"],r["pload_emitter_ohm"]) for r in rows}):
    subset=[r for r in rows if (r["nload_base_top_ohm"],r["nload_emitter_ohm"],r["pload_base_top_ohm"],r["pload_emitter_ohm"])==key]
    if len(subset)!=3:
        raise SystemExit(f"Incomplete temperature triplet for {key}")
    item={"nload_base_top_ohm":key[0],"nload_emitter_ohm":key[1],
          "pload_base_top_ohm":key[2],"pload_emitter_ohm":key[3],
          "all_temperature_pass":all(r["screen_pass"] for r in subset),
          "minimum_margin":min(r["minimum_margin"] for r in subset)}
    candidates.append(item)
ranked=sorted(candidates,key=lambda x:x["minimum_margin"],reverse=True)
(ART/"C4_V1Q_RANKED_CANDIDATES.json").write_text(json.dumps(ranked[:30],indent=2)+"\\n")
passing=[x for x in ranked if x["all_temperature_pass"]]
print(f"C4_V1Q_ALL_TEMP_PASS={len(passing)}/{len(candidates)}")
for x in ranked[:15]:
    print("CANDIDATE",x)
if not passing:
    raise SystemExit("No coordinated nominal candidate passes all strict gates at 0/27/50 C")
