#!/usr/bin/env python3
"""R1.6 trimmer/load and +/-1% fixed-resistor Monte Carlo for LS-Cab."""
import csv, math, random, re, subprocess, tempfile
from collections import Counter
from pathlib import Path

HERE=Path(__file__).resolve().parent
BASE=(HERE/"LS_CAB_TL072_R1.6.cir").read_text()
RLINE=re.compile(r"^(R[0-9]+[A-Z]?)\s+(\S+)\s+(\S+)\s+([^\s;]+)(.*)$",re.I)
CLINE=re.compile(r"^(C[0-9]+)\s+(\S+)\s+(\S+)\s+([^\s;]+)",re.I)
XLINE=re.compile(r"^XU[123][AB]\s+",re.I)

def spice_value(token):
    m=re.fullmatch(r"([+-]?(?:\d+(?:\.\d*)?|\.\d+))([a-zA-Z]*)",token)
    if not m: raise ValueError(token)
    value=float(m.group(1))
    suffix=m.group(2).lower()
    scales={"":1.0,"meg":1e6,"k":1e3,"m":1e-3,"u":1e-6,"n":1e-9,"p":1e-12}
    if suffix not in scales: raise ValueError(f"Unknown suffix in {token}")
    return value*scales[suffix]

def check_bom():
    fixed_r=[]; caps=[]; opamps=0
    for line in BASE.splitlines():
        m=RLINE.match(line)
        if m and m.group(1).upper() not in ("R2A","R2B"):
            fixed_r.append(round(spice_value(m.group(4)),12))
        m=CLINE.match(line)
        if m: caps.append(round(spice_value(m.group(4)),15))
        if XLINE.match(line): opamps+=1
    expected_r=Counter(round(spice_value(x),12) for x,n in [
        ("100",1),("150",1),("820",1),("1k",1),("1.8k",1),("4.3k",1),
        ("6.2k",1),("6.8k",1),("10k",1),("11k",1),("13k",1),("15k",1),
        ("18k",1),("20k",4),("22k",4),("24k",2),("36k",3),("82k",1),
        ("100k",1),("200k",1),("240k",1)] for _ in range(n))
    expected_c=Counter(round(spice_value(x),15) for x,n in [
        ("470p",2),("100n",3),("1n",6),("2.2n",5),("4.7n",4),
        ("10n",2),("22n",2),("1u",1),("100u",2)] for _ in range(n))
    assert len(fixed_r)==30 and Counter(fixed_r)==expected_r, (len(fixed_r),Counter(fixed_r)-expected_r,expected_r-Counter(fixed_r))
    assert len(caps)==27 and Counter(caps)==expected_c, (len(caps),Counter(caps)-expected_c,expected_c-Counter(caps))
    assert opamps==6, opamps
    assert "R2A in trim" in BASE and "R2B trim 0" in BASE
    print("BOM guard PASS: 30 fixed resistors, 27 capacitors, 1 trimmer, 6 TL072 sections")

def run_case(name,wip=.5,load="1Meg",perturb=None):
    text=BASE.replace(".param WIP=0.5",f".param WIP={wip}")
    text=text.replace("RLOAD out 0 1Meg",f"RLOAD out 0 {load}")
    if perturb:
        lines=[]
        for line in text.splitlines():
            m=RLINE.match(line)
            if m and m.group(1).upper() not in ("R2A","R2B"):
                value=spice_value(m.group(4))*perturb.get(m.group(1).upper(),1.0)
                line=f"{m.group(1)} {m.group(2)} {m.group(3)} {value:.12g}{m.group(5)}"
            lines.append(line)
        text="\n".join(lines)+"\n"
    with tempfile.TemporaryDirectory() as td:
        td=Path(td); deck=td/"case.cir"; data=td/"out.dat"
        text=text.replace("LS_CAB_TL072_R1.6_9V_AC.dat",str(data))
        deck.write_text(text)
        p=subprocess.run(["ngspice","-b",str(deck)],capture_output=True,text=True,cwd=HERE)
        if p.returncode: raise RuntimeError(f"{name}: ngspice exit {p.returncode}: {(p.stdout+p.stderr)[-1200:]}")
        rows=[]
        for line in data.read_text().splitlines():
            a=line.split()
            if len(a)>=3:
                try: rows.append((float(a[0]),float(a[1]),float(a[2])))
                except ValueError: pass
        if len(rows)<400: raise RuntimeError(f"{name}: only {len(rows)} AC rows")
        def at(hz):
            f,re_,im_=min(rows,key=lambda x:abs(math.log(x[0]/hz)))
            return 20*math.log10(math.hypot(re_,im_))
        gains={f"g{hz}":at(hz) for hz in (50,100,150,200,500,1000,2000,3000,5000,7000,10000,15000,20000)}
        peak=max(rows,key=lambda x:math.hypot(x[1],x[2]))
        gains["peak_db"]=20*math.log10(math.hypot(peak[1],peak[2]))
        gains["peak_hz"]=peak[0]
        return gains

check_bom()
out=[]
for w in (.05,.10,.25,.50,.75,.90,.95):
    out.append({"test":"trimmer","wiper":w,"load_ohm":1e6,**run_case(f"w{w}",w,"1Meg")})
for load in ("10k","47k","100k","470k","1Meg","10Meg"):
    ohm={"10k":1e4,"47k":47e3,"100k":1e5,"470k":470e3,"1Meg":1e6,"10Meg":1e7}[load]
    out.append({"test":"load","wiper":.5,"load_ohm":ohm,**run_case(f"load{load}",.5,load)})
rng=random.Random(20261209)
rnames=[]
for line in BASE.splitlines():
    m=RLINE.match(line)
    if m and m.group(1).upper() not in ("R2A","R2B"): rnames.append(m.group(1).upper())
assert len(rnames)==30, len(rnames)
for n in range(100):
    factors={name:rng.uniform(.99,1.01) for name in rnames}
    out.append({"test":"mc_1pct","sample":n+1,"wiper":.5,"load_ohm":1e6,**run_case(f"mc{n+1}",.5,"1Meg",factors)})
with (HERE/"LS_CAB_R1.6_SENSITIVITY.csv").open("w",newline="") as f:
    fields=sorted({k for row in out for k in row})
    w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(out)
mc=[x for x in out if x["test"]=="mc_1pct"]
with (HERE/"LS_CAB_R1.6_SENSITIVITY_SUMMARY.txt").open("w") as f:
    f.write("LS-Cab R1.6 sensitivity: ngspice 45.2 / TI SLOJ067 TL072\n")
    f.write("100 seeded independent uniform +/-1% fixed-resistor trials; capacitors nominal.\n")
    f.write("BOM guard: 30 fixed resistors, 27 capacitors, 1 trimmer, 6 TL072 sections.\n")
    for key in ("g50","g100","g150","g200","g500","g1000","g2000","g3000","g5000","g7000","g10000","g15000","g20000","peak_db","peak_hz"):
        v=sorted(x[key] for x in mc)
        f.write(f"{key}: min={v[0]:.4f}, median={v[len(v)//2]:.4f}, max={v[-1]:.4f}\n")
    for test in ("trimmer","load"):
        f.write(f"\n{test.upper()} sweep:\n")
        for x in [r for r in out if r["test"]==test]:
            f.write(f"wiper={x['wiper']}, load={x['load_ohm']:.0f} ohm, peak={x['peak_hz']:.2f} Hz/{x['peak_db']:.3f} dB, 1k={x['g1000']:.3f} dB, 5k={x['g5000']:.3f} dB, 10k={x['g10000']:.3f} dB\n")
print("Completed",len(out),"ngspice cases")
print((HERE/"LS_CAB_R1.6_SENSITIVITY_SUMMARY.txt").read_text())
