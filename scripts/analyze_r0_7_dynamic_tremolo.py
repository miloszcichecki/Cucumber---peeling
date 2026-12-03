#!/usr/bin/env python3
"""Analyze the R0.7 full-connected dynamic tremolo diagnostic data."""
from pathlib import Path
import json, math, statistics
ROOT=Path(__file__).resolve().parents[1]
data_path=ROOT/"artifacts/dynamic-tremolo/dynamic-tremolo.dat"
log_path=ROOT/"artifacts/dynamic-tremolo/ngspice.log"
summary_path=ROOT/"artifacts/dynamic-tremolo/summary.json"
rows=[]
for line in data_path.read_text().splitlines():
    try: vals=[float(x) for x in line.split()]
    except ValueError: continue
    if len(vals)>=12 and all(math.isfinite(x) for x in vals[:12]): rows.append(vals[:12])
if len(rows)<1000: raise SystemExit(f"Insufficient transient rows: {len(rows)}")
names=["time","tosc1","tosc3","v5a_plate","v5b_plate","lamp_state","ldr_target","ldr_state","int_wiper","norm_dry","vib_dry","mix"]
cols={n:[r[i] for r in rows] for i,n in enumerate(names)}
t=cols["time"]; start,stop=2.0,8.0
ix=[i for i,x in enumerate(t) if start<=x<=stop]
if len(ix)<1000: raise SystemExit("2..8 s diagnostic window incomplete")
def envelope(name,window_s=0.02):
    vals=cols[name]; out=[]; k=0
    while k<len(ix):
        lo=t[ix[k]]; q=[]
        while k<len(ix) and t[ix[k]]<lo+window_s:
            q.append(vals[ix[k]]); k+=1
        if len(q)>=10:
            m=sum(q)/len(q); out.append(math.sqrt(sum((x-m)**2 for x in q)/len(q)))
    if not out: return {"windows":0,"mean_rms":None,"min_rms":None,"max_rms":None,"mod_depth_pct":None}
    mn=min(out); mx=max(out); av=statistics.mean(out)
    return {"windows":len(out),"mean_rms":av,"min_rms":mn,"max_rms":mx,"mod_depth_pct":(100*(mx-mn)/(mx+mn) if mx+mn else 0.0)}
osc=cols["tosc1"]; osc_mean=statistics.mean(osc[i] for i in ix); crossings=[]
for a,b in zip(ix,ix[1:]):
    y0=osc[a]-osc_mean; y1=osc[b]-osc_mean
    if y0<=0<y1 and t[b]>t[a]:
        crossings.append(t[a]+(t[b]-t[a])*(-y0)/(y1-y0))
periods=[b-a for a,b in zip(crossings,crossings[1:]) if b-a>0.05]
frequency=1/statistics.mean(periods) if periods else None
def extrema(name):
    x=[cols[name][i] for i in ix]
    return {"min":min(x),"max":max(x),"mean":statistics.mean(x)}
result={
 "status":"SIMULATION_COMPLETE_DIAGNOSTIC_ONLY","window_s":[start,stop],"samples":len(ix),
 "oscillator_frequency_hz":frequency,"oscillator_positive_crossings":len(crossings),
 "lamp_state":extrema("lamp_state"),"ldr_target_ohm":extrema("ldr_target"),"ldr_state_ohm":extrema("ldr_state"),
 "normal_branch_envelope":envelope("norm_dry"),"vibrato_pre_intensity_envelope":envelope("vib_dry"),
 "vibrato_post_intensity_envelope":envelope("int_wiper"),"combined_mix_envelope":envelope("mix"),
 "interpretation":"Behavioral lamp/LDR surrogate characterization only; no factory-accuracy or hardware acceptance is implied."
}
summary_path.write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
if not log_path.exists() or "ngspice-45.2 done" not in log_path.read_text(): raise SystemExit("ngspice completion marker missing")
