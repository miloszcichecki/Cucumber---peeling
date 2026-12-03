#!/usr/bin/env python3
from pathlib import Path
import json,math,statistics
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/"artifacts/tremolo-crosstalk"
names=["time","tosc1","lamp","ldr","B","C","D","PN1","PN2","PV1","PV2","norm","vib","intensity","mix","speaker"]
def analyze(mode):
    rows=[]
    for line in (OUT/f"{mode}.dat").read_text().splitlines():
        try: v=[float(x) for x in line.split()]
        except ValueError: continue
        if len(v)>=len(names) and all(math.isfinite(x) for x in v[:len(names)]): rows.append(v[:len(names)])
    if len(rows)<10000: raise SystemExit(f"{mode}: insufficient rows {len(rows)}")
    c={n:[r[i] for r in rows] for i,n in enumerate(names)}; t=c["time"]
    ix=[i for i,x in enumerate(t) if 2<=x<=8]
    def env(name,w):
        vals=c[name]; rms=[]; k=0
        while k<len(ix):
            start=t[ix[k]]; q=[]
            while k<len(ix) and t[ix[k]]<start+w:
                q.append(vals[ix[k]]); k+=1
            if len(q)>=10:
                m=sum(q)/len(q); rms.append(math.sqrt(sum((x-m)**2 for x in q)/len(q)))
        return {"windows":len(rms),"mean_rms":statistics.mean(rms),"min_rms":min(rms),"max_rms":max(rms),"mod_depth_pct":100*(max(rms)-min(rms))/(max(rms)+min(rms))}
    def rail(name):
        x=[c[name][i] for i in ix]; return {"mean_v":statistics.mean(x),"min_v":min(x),"max_v":max(x),"ripple_pp_v":max(x)-min(x)}
    osc=c["tosc1"]; mean=statistics.mean(osc[i] for i in ix); cross=[]
    for a,b in zip(ix,ix[1:]):
        y0=osc[a]-mean; y1=osc[b]-mean
        if y0<=0<y1: cross.append(t[a]+(t[b]-t[a])*(-y0)/(y1-y0))
    per=[b-a for a,b in zip(cross,cross[1:]) if b-a>.05]
    return {"mode":mode,"samples":len(ix),"oscillator_hz":1/statistics.mean(per) if per else None,
      "lamp_range":[min(c["lamp"][i] for i in ix),max(c["lamp"][i] for i in ix)],
      "ldr_range_ohm":[min(c["ldr"][i] for i in ix),max(c["ldr"][i] for i in ix)],
      "rails":{"B":rail("B"),"C":rail("C"),"D":rail("D")},
      "envelopes_20ms":{n:env(n,.02) for n in ["norm","vib","intensity","mix","speaker"]},
      "envelopes_100ms":{n:env(n,.1) for n in ["norm","vib","intensity","mix","speaker"]}}
result={"status":"DIAGNOSTIC_ONLY","window_s":[2,8],"active":analyze("active"),"disabled":analyze("disabled"),
"interpretation":"Compare active vs disabled to separate oscillator/lamp/LDR coupling from baseline HT/mains envelope. No acceptance PASS."}
(OUT/"summary.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
