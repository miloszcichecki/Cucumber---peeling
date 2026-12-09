#!/usr/bin/env python3
"""Middlebrook-style series injection estimate of TL072 unity-follower loop margin."""
import csv, math, subprocess, tempfile
from pathlib import Path
HERE=Path(__file__).resolve().parent
MODEL=(HERE/"TL072_TI.lib").resolve()
CAPS=("0","100p","1n","10n","100n","1u")
LOADS=("10k","47k")
SERIES=("0.001","1k")
def run(cap,load,rser):
    with tempfile.TemporaryDirectory() as td:
        td=Path(td); cir=td/"loop.cir"; dat=td/"loop.dat"
        cir.write_text(f"""* TL072 SLOJ067 unity follower loop-gain injection
.include {MODEL}
VCC vcc 0 DC 12
VREF vref 0 DC 6
XU1 vref fb vcc 0 out TL072
VTEST out fb DC 0 AC 1
RSER out loadnode {rser}
RLOAD loadnode 0 {load}
CLOAD loadnode 0 {cap}
.control
set noaskquit
set wr_singlescale
set wr_vecnames
op
ac dec 150 100 100Meg
wrdata {dat} v(out)
quit
.endc
.end
""")
        p=subprocess.run(["ngspice","-b",str(cir)],capture_output=True,text=True,cwd=HERE)
        if p.returncode or not dat.exists(): raise RuntimeError((p.stdout+p.stderr)[-2500:])
        rows=[]
        for line in dat.read_text().splitlines():
            a=line.split()
            try:
                z=[float(v) for v in a]
                if len(z)>=3 and z[0]>0: rows.append((z[0],complex(z[1],z[2])))
            except ValueError: pass
        if len(rows)<300: raise RuntimeError(f"Only {len(rows)} loop gain rows")
        return rows
def crossing(rows):
    vals=[]
    for f,h in rows:
        den=1-h
        if abs(den)<1e-14: continue
        t=h/den
        vals.append((f,20*math.log10(abs(t)),math.degrees(math.atan2(t.imag,t.real))))
    crosses=[]
    for a,b in zip(vals,vals[1:]):
        if (a[1]>=0 and b[1]<=0) or (a[1]<=0 and b[1]>=0):
            q=(0-a[1])/(b[1]-a[1])
            lf=math.log(a[0])+q*(math.log(b[0])-math.log(a[0]))
            ph=a[2]+q*(b[2]-a[2])
            pm=180+ph
            crosses.append((math.exp(lf),pm,ph))
    if not crosses: return None
    # Use first descending 0-dB crossing.
    return crosses[0]
results=[]
for rs in SERIES:
  for cap in CAPS:
    for load in LOADS:
      rows=run(cap,load,rs)
      c=crossing(rows)
      results.append({"series_ohm":rs,"load_ohm":load,"load_cap":cap,
                      "unity_cross_Hz":c[0] if c else None,
                      "phase_margin_deg":c[1] if c else None,
                      "phase_at_cross_deg":c[2] if c else None})
with (HERE/"LS_CAB_R1.6_TL072_LOOPGAIN.csv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(results[0]));w.writeheader();w.writerows(results)
with (HERE/"LS_CAB_R1.6_TL072_LOOPGAIN_SUMMARY.txt").open("w") as f:
    f.write("TL072 SLOJ067 unity-follower loop-gain estimate using series voltage injection.\n")
    f.write("T = H/(1-H), H=Vout/Vtest; phase margin at first 0 dB loop-gain crossing.\n")
    f.write("This validates the macro-model follower under representative load stress; it is not a full six-stage in-circuit return-ratio analysis.\n\n")
    for x in results:
        f.write(f"Rseries={x['series_ohm']} load={x['load_ohm']} Cload={x['load_cap']}: fc={x['unity_cross_Hz'] if x['unity_cross_Hz'] else 'none'} Hz, PM={x['phase_margin_deg'] if x['phase_margin_deg'] else 'none'} deg\n")
print((HERE/"LS_CAB_R1.6_TL072_LOOPGAIN_SUMMARY.txt").read_text())
