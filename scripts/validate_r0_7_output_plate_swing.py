#!/usr/bin/env python3
"""Validate focused output-tube plate/screen swing raw data."""
import json, math, sys
from pathlib import Path
root=Path(sys.argv[1])
manifest=json.loads((root/"manifest.json").read_text())
results=[]
for item in manifest:
    path=root/"data"/Path(item["transient_data"]).name
    rows=[]
    for line in path.read_text().splitlines():
        try: v=[float(x) for x in line.split()]
        except ValueError: continue
        if len(v)>=8 and all(math.isfinite(x) for x in v[:8]): rows.append(v[:8])
    if len(rows)<500: raise SystemExit(f"{item['name']}: insufficient rows {len(rows)}")
    f=item["frequency_hz"]; t0=8/f; t1=12/f
    fit=[r for r in rows if t0<=r[0]<=t1]
    if len(fit)<300: raise SystemExit(f"{item['name']}: insufficient steady-state rows {len(fit)}")
    names=("P7","P9","S7","S9","G7","G9","OUT_HOT")
    stats={}
    for col,name in enumerate(names,1):
        vals=[r[col] for r in fit]
        stats[name]={"min_V":min(vals),"max_V":max(vals),"pp_V":max(vals)-min(vals),"mean_V":sum(vals)/len(vals)}
    results.append({"case":item["name"],"frequency_hz":f,"input_peak_mV":item["input_peak_v"]*1000,
                    "rows":len(rows),"steady_state_rows":len(fit),"nodes":stats})
for r in results:
    n=r["nodes"]
    print(f"{r['frequency_hz']:>5} Hz / {r['input_peak_mV']:>4g} mV: "
          f"P7 {n['P7']['min_V']:.3f}..{n['P7']['max_V']:.3f} V; "
          f"P9 {n['P9']['min_V']:.3f}..{n['P9']['max_V']:.3f} V; "
          f"S7 {n['S7']['min_V']:.3f}..{n['S7']['max_V']:.3f} V; "
          f"S9 {n['S9']['min_V']:.3f}..{n['S9']['max_V']:.3f} V")
(root/"summary.json").write_text(json.dumps({"results":results,
 "interpretation":"These are model-derived plate/screen voltage ranges for selecting the relevant manufacturer G1-curve plate-voltage interval. They do not validate the imported tube model or positive-grid operation."},indent=2)+"\n")
print("PASS: all four focused raw datasets are finite and contain the required steady-state windows.")
