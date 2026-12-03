#!/usr/bin/env python3
"""Validate output-stage G1 excursions and identify model-validity boundary."""
import json, math, sys
from pathlib import Path

root=Path(sys.argv[1])
manifest=json.loads((root/"manifest.json").read_text())
results=[]
for item in manifest:
    path=root/"data"/Path(item["transient_data"]).name
    rows=[]
    for line in path.read_text().splitlines():
        p=line.split()
        try: vals=[float(x) for x in p]
        except ValueError: continue
        if len(vals)>=7 and all(math.isfinite(x) for x in vals[:7]):
            rows.append(vals[:7])
    if len(rows)<500: raise SystemExit(f"{item['name']}: insufficient transient rows {len(rows)}")
    f=item["frequency_hz"]; t0=8/f; t1=12/f
    fit=[r for r in rows if t0<=r[0]<=t1]
    if len(fit)<300: raise SystemExit(f"{item['name']}: insufficient steady-state rows {len(fit)}")
    # wr_singlescale columns: time, OUT_HOT, JV1, G7, G8, G9, G10.
    grids=[[r[col] for r in fit] for col in range(3,7)]
    maxima=[max(v) for v in grids]; minima=[min(v) for v in grids]
    results.append({"frequency_hz":f,"input_peak_v":item["input_peak_v"],
      "input_peak_mv":item["input_peak_v"]*1000,
      "output_peak_v":max(abs(r[1]) for r in fit),
      "g1_max_v_by_tube":{"V7":maxima[0],"V8":maxima[1],"V9":maxima[2],"V10":maxima[3]},
      "g1_min_v_by_tube":{"V7":minima[0],"V8":minima[1],"V9":minima[2],"V10":minima[3]},
      "maximum_g1_v":max(maxima),"minimum_g1_v":min(minima),
      "positive_g1_boundary_reached":max(maxima)>=0,
      "rows":len(rows),"fit_rows":len(fit)})
for f in sorted({r["frequency_hz"] for r in results}):
    subset=sorted([r for r in results if r["frequency_hz"]==f],key=lambda r:r["input_peak_v"])
    first=next((r for r in subset if r["positive_g1_boundary_reached"]),None)
    if first:
        prev=max((r for r in subset if r["input_peak_v"]<first["input_peak_v"]),key=lambda r:r["input_peak_v"],default=None)
        lo=prev["input_peak_mv"] if prev else None
        print(f"{f:>6} Hz: first non-negative G1 at {first['input_peak_mv']:g} mV peak; "
              f"previous tested level {lo if lo is not None else 'none'} mV")
    else:
        print(f"{f:>6} Hz: G1 remains negative through {subset[-1]['input_peak_mv']:g} mV peak")
(root/"summary.json").write_text(json.dumps({"results":results,
 "interpretation":"The first non-negative G1 sample is a model-validity boundary only. The imported 6L6GC model has no G1 current branch; do not interpret positive-G1 operation, clipping, blocking or recovery as physical."},indent=2)+"\n")
print("PASS: all G1-boundary transient datasets parsed; physical validity still ends at positive G1.")
