#!/usr/bin/env python3
"""Validate AC/transient fundamental agreement for the R0.7 VIBRATO grid."""
import json, math, sys
from pathlib import Path

root=Path(sys.argv[1])
manifest=json.loads((root/"manifest.json").read_text())

def read(path):
    rows=[]
    for line in path.read_text().splitlines():
        p=line.split()
        try: vals=[float(x) for x in p]
        except ValueError: continue
        if len(vals)>=3 and all(math.isfinite(x) for x in vals[:3]):
            rows.append(vals[:3])
    return rows

results=[]
for item in manifest:
    ac=read(root/item["ac_data"].split("artifacts/insitu-frequency-grid/")[-1])
    tr=read(root/item["transient_data"].split("artifacts/insitu-frequency-grid/")[-1])
    if len(ac)!=1: raise SystemExit(f"{item['name']}: expected one AC point, got {len(ac)}")
    if len(tr)<500: raise SystemExit(f"{item['name']}: too few transient rows: {len(tr)}")
    # wr_singlescale gives [frequency/time, value1, value2].
    ac_db, ac_phase=ac[0][1], ac[0][2]
    f=item["frequency_hz"]; t0=8/f; t1=12/f
    fit=[r for r in tr if t0<=r[0]<=t1]
    if len(fit)<300: raise SystemExit(f"{item['name']}: insufficient steady-state fit samples")
    w=2*math.pi*f
    # Least-squares fit y=a*sin(wt)+b*cos(wt)+c using normal equations.
    # Solve the 3x3 system by pivoted Gaussian elimination.
    def solve(A,b):
        A=[list(row)+[v] for row,v in zip(A,b)]
        for k in range(3):
            p=max(range(k,3),key=lambda i:abs(A[i][k]))
            A[k],A[p]=A[p],A[k]
            if abs(A[k][k])<1e-18: raise SystemExit("singular sine-fit matrix")
            q=A[k][k]
            for j in range(k,4): A[k][j]/=q
            for i in range(3):
                if i==k: continue
                q=A[i][k]
                for j in range(k,4): A[i][j]-=q*A[k][j]
        return [A[i][3] for i in range(3)]
    def fit_sine(col):
        X=[[math.sin(w*r[0]),math.cos(w*r[0]),1.0] for r in fit]
        y=[r[col] for r in fit]
        A=[[sum(row[i]*row[j] for row in X) for j in range(3)] for i in range(3)]
        b=[sum(X[k][i]*y[k] for k in range(len(X))) for i in range(3)]
        return solve(A,b)
    yo=fit_sine(1); yi=fit_sine(2)
    ao=math.hypot(yo[0],yo[1]); ai=math.hypot(yi[0],yi[1])
    if ai<=0 or ao<=0: raise SystemExit(f"{item['name']}: zero fitted amplitude")
    gain=ao/ai
    phase=math.atan2(yo[1],yo[0])-math.atan2(yi[1],yi[0])
    ac_gain=10**(ac_db/20)
    gain_delta=100*(gain/ac_gain-1)
    phase_delta=(math.degrees(phase-ac_phase)+180)%360-180
    results.append({"frequency_hz":f,"ac_gain":ac_gain,"transient_gain":gain,
                    "gain_delta_percent":gain_delta,"ac_phase_deg":math.degrees(ac_phase),
                    "transient_phase_deg":math.degrees(phase),
                    "phase_delta_deg":phase_delta,"transient_rows":len(tr),
                    "fit_rows":len(fit)})
for r in results:
    print(f"{r['frequency_hz']:>6} Hz: gain delta {r['gain_delta_percent']:+.4f}%, "
          f"phase delta {r['phase_delta_deg']:+.4f} deg")
(root/"summary.json").write_text(json.dumps({"results":results},indent=2)+"\n")
print("PASS: all frequency-grid datasets parsed and compared; review numerical deltas before acceptance.")
