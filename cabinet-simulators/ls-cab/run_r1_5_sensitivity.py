#!/usr/bin/env python3
"""Parameter/load and +/-1% resistor Monte Carlo for LS-Cab R1.5."""
import csv, math, random, re, subprocess, tempfile
from pathlib import Path

HERE=Path(__file__).resolve().parent
BASE=(HERE/"LS_CAB_TL072_R1.5.cir").read_text()
RLINE=re.compile(r"^(R(?:[0-9]+)[A-Z]?)\s+(\S+)\s+(\S+)\s+([^\s;]+)(.*)$",re.I)

def run_case(name, wip=.5, load="1Meg", perturb=None):
    text=BASE.replace(".param WIP=0.5",f".param WIP={wip}")
    text=text.replace("RLOAD out 0 1Meg",f"RLOAD out 0 {load}")
    if perturb:
        lines=[]
        for line in text.splitlines():
            m=RLINE.match(line)
            if m and m.group(1).upper() not in ("R2A","R2B","RLOAD"):
                try:
                    val=float(m.group(4))
                    # SPICE suffix conversion for values in this netlist
                    suffix=m.group(4)[len(m.group(4).rstrip("kKmMuUnNpP")):]
                    scale={"k":1e3,"K":1e3,"m":1e-3,"u":1e-6,"n":1e-9,"p":1e-12}.get(suffix,1)
                    base=val*scale
                    factor=perturb.get(m.group(1).upper(),1.0)
                    new=base*factor
                    if suffix in ("k","K"): value=f"{new/1e3:.9g}k"
                    elif suffix=="m": value=f"{new/1e-3:.9g}m"
                    elif suffix=="u": value=f"{new/1e-6:.9g}u"
                    elif suffix=="n": value=f"{new/1e-9:.9g}n"
                    elif suffix=="p": value=f"{new/1e-12:.9g}p"
                    else: value=f"{new:.9g}"
                    line=f"{m.group(1)} {m.group(2)} {m.group(3)} {value}{m.group(5)}"
                except Exception:
                    pass
            lines.append(line)
        text="\n".join(lines)+"\n"
    with tempfile.TemporaryDirectory() as td:
        td=Path(td); deck=td/"case.cir"; data=td/"out.dat"; log=td/"run.log"
        text=text.replace("LS_CAB_TL072_R1.5_AC.dat",str(data))
        deck.write_text(text)
        p=subprocess.run(["ngspice","-b",str(deck)],capture_output=True,text=True)
        log.write_text(p.stdout+"\n"+p.stderr)
        if p.returncode: raise RuntimeError(f"{name}: ngspice exit {p.returncode}: {p.stderr[-1000:]}")
        rows=[]
        for line in data.read_text().splitlines():
            a=line.split()
            if len(a)>=3:
                try: rows.append((float(a[0]),float(a[1]),float(a[2])))
                except ValueError: pass
        if len(rows)<120: raise RuntimeError(f"{name}: only {len(rows)} AC rows")
        def at(hz):
            f,re_,im_=min(rows,key=lambda x:abs(math.log(x[0]/hz)))
            return 20*math.log10(math.hypot(re_,im_))
        gains={f"g{hz}":at(hz) for hz in (50,100,150,500,1000,2000,5000,10000)}
        gains["peak_db"],gains["peak_hz"]=max((20*math.log10(math.hypot(r,i)),f) for f,r,i in rows)[0],max(rows,key=lambda x:math.hypot(x[1],x[2]))[0]
        return gains

out=[]
# Trimmer sensitivity at a nominal 1 MOhm measurement input.
for w in (.05,.10,.25,.50,.75,.90,.95):
    out.append({"test":"trimmer","wiper":w,"load_ohm":1e6,**run_case(f"w{w}",w,"1Meg")})
# Output loading sensitivity at nominal wiper.
for load in ("10k","47k","100k","470k","1Meg","10Meg"):
    ohm={"10k":1e4,"47k":47e3,"100k":1e5,"470k":470e3,"1Meg":1e6,"10Meg":1e7}[load]
    out.append({"test":"load","wiper":.5,"load_ohm":ohm,**run_case(f"load{load}",.5,load)})
# 100 seeded independent uniform +/-1% resistor tolerance trials; each resistor independently varied.
rng=random.Random(20261209)
rnames=[]
for line in BASE.splitlines():
    m=RLINE.match(line)
    if m and m.group(1).upper() not in ("R2A","R2B","RLOAD"): rnames.append(m.group(1).upper())
for n in range(100):
    factors={name:rng.uniform(.99,1.01) for name in rnames}
    out.append({"test":"mc_1pct","sample":n+1,"wiper":.5,"load_ohm":1e6,**run_case(f"mc{n+1}",.5,"1Meg",factors)})
with (HERE/"LS_CAB_R1.5_SENSITIVITY.csv").open("w",newline="") as f:
    fields=sorted({k for row in out for k in row})
    w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(out)
# compact statistical summary for the 100 tolerance runs
mc=[x for x in out if x["test"]=="mc_1pct"]
with (HERE/"LS_CAB_R1.5_SENSITIVITY_SUMMARY.txt").open("w") as f:
    f.write("LS-Cab R1.5 sensitivity: ngspice vendor TL072 macro-model\n")
    f.write("100 independent seeded uniform +/-1% resistor trials; trimmer and load sweeps are separate nominal tests.\n")
    for key in ("g50","g100","g150","g500","g1000","g2000","g5000","g10000","peak_db","peak_hz"):
        v=sorted(x[key] for x in mc)
        f.write(f"{key}: min={v[0]:.4f}, median={v[len(v)//2]:.4f}, max={v[-1]:.4f}\n")
    for test in ("trimmer","load"):
        f.write(f"\n{test.upper()} sweep:\n")
        for x in [r for r in out if r["test"]==test]:
            f.write(f"wiper={x['wiper']}, load={x['load_ohm']:.0f} ohm, peak={x['peak_hz']:.2f} Hz/{x['peak_db']:.3f} dB, 1k={x['g1000']:.3f} dB, 5k={x['g5000']:.3f} dB\n")
print("Completed",len(out),"ngspice cases")
print((HERE/"LS_CAB_R1.5_SENSITIVITY_SUMMARY.txt").read_text())
