#!/usr/bin/env python3
"""Summarize C4 operating-point and differential impedance headroom sweep."""
from pathlib import Path
import csv, re, sys, json

ART=Path(sys.argv[1]) if len(sys.argv)>1 else Path("artifacts")
def val(txt, key):
    m=re.search(rf"(?im)^\\s*{re.escape(key)}\\s*=\\s*([-+0-9.eE]+)",txt)
    if not m: return None
    return float(m.group(1))
rows=[]
for p in sorted(ART.glob("C4_*.log")):
    t=p.read_text(errors="replace")
    rb=int(re.search(r"RB(\\d+)",p.name).group(1))
    re_=int(re.search(r"RE(\\d+)",p.name).group(1))
    def pick(pattern):
        m=re.search(pattern,t,re.I)
        return float(m.group(1)) if m else None
    row={
      "r_base_top_kohm":rb,"r_emitter_ohm":re_,
      "ka_v":pick(r"v\\(ka\\)\\s*=\\s*([-+0-9.eE]+)"),
      "pn1_v":pick(r"v\\(pn1\\)\\s*=\\s*([-+0-9.eE]+)"),
      "nload_base_v":pick(r"v\\(nload_base\\)\\s*=\\s*([-+0-9.eE]+)"),
      "nload_e_v":pick(r"v\\(nload_e\\)\\s*=\\s*([-+0-9.eE]+)"),
      "nload_ic_a":pick(r"@q_nload\\[ic\\]\\s*=\\s*([-+0-9.eE]+)"),
      "pload_ic_a":pick(r"@q_pload\\[ic\\]\\s*=\\s*([-+0-9.eE]+)"),
      "vce_v":pick(r"nload_vce\\s*=\\s*([-+0-9.eE]+)"),
      "zka_100_ohm":pick(r"zka_100\\s*=\\s*([-+0-9.eE]+)"),
      "zka_1k_ohm":pick(r"zka_1k\\s*=\\s*([-+0-9.eE]+)"),
      "zka_1k_phase_rad":pick(r"zka_1k_phase\\s*=\\s*([-+0-9.eE]+)"),
      "zka_10k_ohm":pick(r"zka_10k\\s*=\\s*([-+0-9.eE]+)"),
      "zka_10k_phase_rad":pick(r"zka_10k_phase\\s*=\\s*([-+0-9.eE]+)"),
    }
    if row["nload_ic_a"] is not None and row["vce_v"] is not None and row["zka_1k_ohm"] is not None:
      row["current_error_pct"]=100*(row["nload_ic_a"]/1.32478e-3-1)
      row["zka_error_pct"]=100*(row["zka_1k_ohm"]/58193.9178-1)
      row["screen_pass"]=abs(row["current_error_pct"])<=1 and row["vce_v"]>=0.5 and abs(row["zka_error_pct"])<=1
    else: row["screen_pass"]=False
    rows.append(row)
if len(rows)!=15: raise SystemExit(f"Expected 15 C4 logs, found {len(rows)}")
with (ART/"C4_HEADROOM_SWEEP.csv").open("w",newline="") as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
(ART/"C4_HEADROOM_SWEEP.json").write_text(json.dumps(rows,indent=2)+"\\n")
for r in rows:
 print("RB={r_base_top_kohm}k RE={r_emitter_ohm}R | I={nload_ic_a}A VCE={vce_v}V Z1k={zka_1k_ohm}ohm | current_err={current_error_pct}%, Z_err={zka_error_pct}% PASS={screen_pass}".format(**r))
passed=[r for r in rows if r["screen_pass"]]
print(f"C4_SCREEN_PASS={len(passed)}/{len(rows)}")
